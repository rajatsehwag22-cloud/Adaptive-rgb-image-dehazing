"""PYNQ driver for the E5.1 HLS pixel core.

The HLS IP performs per-pixel atmospheric/transmission estimation and then
physical reconstruction plus the fixed E3-E RGB-chroma blend. OpenCV-guided
transmission refinement and E5.1 adaptive chroma remain on the PS.
"""

import struct
import time

import numpy as np


REG = {
    "control": 0x00,
    "rgb": 0x10,
    "atmospheric_map": 0x1C,
    "transmission": 0x28,
    "output": 0x34,
    "width": 0x40,
    "height": 0x48,
    "mode": 0x50,
    "a_far_r": 0x58,
    "a_far_g": 0x60,
    "a_far_b": 0x68,
    "a_near_r": 0x70,
    "a_near_g": 0x78,
    "a_near_b": 0x80,
    "i_max": 0x88,
    "omega": 0x90,
    "t_min": 0x98,
    "chroma_strength": 0xA0,
}


def _float_register(value):
    return struct.unpack("<I", struct.pack("<f", float(value)))[0]


class PynqE51PixelAccelerator:
    """Drive the `e51_pixel_core_0` HLS block in a loaded PYNQ overlay."""

    def __init__(self, bitfile, ip_name="e51_pixel_core_0", timeout=120.0):
        try:
            from pynq import Overlay, allocate
        except ImportError as exc:
            raise RuntimeError("PYNQ Python packages are required for --overlay.") from exc

        self._allocate = allocate
        self.timeout = float(timeout)
        self.overlay = Overlay(str(bitfile), download=True)
        try:
            self.ip = getattr(self.overlay, ip_name)
        except AttributeError as exc:
            raise RuntimeError(
                "Overlay has no IP named '{}'. Check that the matching .hwh file "
                "is beside the .bit file.".format(ip_name)
            ) from exc
        self._shape = None
        self._buffers = None

    def _ensure_buffers(self, height, width):
        requested_shape = (int(height), int(width))
        if (
            self._shape is not None
            and requested_shape[0] <= self._shape[0]
            and requested_shape[1] <= self._shape[1]
        ):
            self.ip.write(REG["width"], requested_shape[1])
            self.ip.write(REG["height"], requested_shape[0])
            return

        # Keep one allocation sized to the largest frame seen so far. Images
        # in a batch often have different dimensions; reallocating CMA buffers
        # for each frame can fragment the board's contiguous DMA memory.
        shape = requested_shape
        if self._shape is not None:
            shape = (
                max(requested_shape[0], self._shape[0]),
                max(requested_shape[1], self._shape[1]),
            )
        if self._buffers is not None:
            for buf in self._buffers:
                try:
                    buf.freebuffer()
                except (AttributeError, RuntimeError):
                    pass

        pixels = shape[0] * shape[1]
        self._buffers = (
            self._allocate(shape=(pixels * 3,), dtype=np.float32),
            self._allocate(shape=(pixels * 3,), dtype=np.float32),
            self._allocate(shape=(pixels,), dtype=np.float32),
            self._allocate(shape=(pixels * 3,), dtype=np.float32),
        )
        self._shape = shape
        self._program_addresses()
        self.ip.write(REG["width"], requested_shape[1])
        self.ip.write(REG["height"], requested_shape[0])

    def _program_addresses(self):
        if self._buffers is None:
            return
        names = ("rgb", "atmospheric_map", "transmission", "output")
        for name, buf in zip(names, self._buffers):
            addr = int(buf.device_address)
            offset = REG[name]
            self.ip.write(offset, addr & 0xFFFFFFFF)
            self.ip.write(offset + 4, (addr >> 32) & 0xFFFFFFFF)

    def _set_common_args(self, a_far, a_near, i_max, cfg):
        self.ip.write(REG["a_far_r"], _float_register(a_far[0]))
        self.ip.write(REG["a_far_g"], _float_register(a_far[1]))
        self.ip.write(REG["a_far_b"], _float_register(a_far[2]))
        self.ip.write(REG["a_near_r"], _float_register(a_near[0]))
        self.ip.write(REG["a_near_g"], _float_register(a_near[1]))
        self.ip.write(REG["a_near_b"], _float_register(a_near[2]))
        self.ip.write(REG["i_max"], _float_register(i_max))
        self.ip.write(REG["omega"], _float_register(cfg.omega))
        self.ip.write(REG["t_min"], _float_register(cfg.t_min))
        self.ip.write(
            REG["chroma_strength"], _float_register(cfg.color_preserve_strength)
        )

    def _run(self, mode):
        self.ip.write(REG["mode"], int(mode))
        self.ip.write(REG["control"], 0x01)
        deadline = time.monotonic() + self.timeout
        while time.monotonic() < deadline:
            if self.ip.read(REG["control"]) & 0x02:
                return
            time.sleep(0.001)
        raise TimeoutError("Timed out waiting for e51_pixel_core_0.")

    def _check_config(self, cfg):
        if abs(float(cfg.gamma) - 2.0) > 1.0e-7:
            raise ValueError("The current HLS core implements the selected gamma=2.0 only.")
        if cfg.adaptive_omega:
            raise ValueError("The current HLS core does not implement adaptive omega.")

    def atmospheric_map_and_transmission(self, rgb, a_far, a_near, cfg):
        self._check_config(cfg)
        height, width = rgb.shape[:2]
        pixels = height * width
        self._ensure_buffers(height, width)
        rgb_buf, a_map_buf, t_buf, _ = self._buffers
        rgb_buf[:pixels * 3] = np.asarray(rgb, dtype=np.float32).reshape(-1)
        rgb_buf.sync_to_device()

        # Match atmospheric_map()'s grayscale of A_far, which defines i_max.
        from dehazing.core import gray
        i_max = float(gray(np.asarray(a_far, dtype=np.float32).reshape(1, 1, 3))[0, 0])
        self._set_common_args(a_far, a_near, i_max, cfg)
        self._run(mode=0)

        a_map_buf.sync_from_device()
        t_buf.sync_from_device()
        # Keep results independent of DMA storage. The reconstruction pass
        # reuses these buffers and would otherwise overwrite the raw
        # transmission map before callers can inspect it.
        return (
            a_map_buf[:pixels * 3].reshape(height, width, 3).copy(),
            t_buf[:pixels].reshape(height, width).copy(),
        )

    def reconstruct_e3e(self, rgb, atmospheric_map, refined_transmission, cfg):
        self._check_config(cfg)
        height, width = rgb.shape[:2]
        pixels = height * width
        self._ensure_buffers(height, width)
        rgb_buf, a_map_buf, t_buf, out_buf = self._buffers
        rgb_buf[:pixels * 3] = np.asarray(rgb, dtype=np.float32).reshape(-1)
        a_map_buf[:pixels * 3] = np.asarray(atmospheric_map, dtype=np.float32).reshape(-1)
        t_buf[:pixels] = np.asarray(refined_transmission, dtype=np.float32).reshape(-1)
        rgb_buf.sync_to_device()
        a_map_buf.sync_to_device()
        t_buf.sync_to_device()
        self._run(mode=1)
        out_buf.sync_from_device()
        return out_buf[:pixels * 3].reshape(height, width, 3).copy()

    def close(self):
        if self._buffers is not None:
            for buf in self._buffers:
                try:
                    buf.freebuffer()
                except (AttributeError, RuntimeError):
                    pass
            self._buffers = None
            self._shape = None
