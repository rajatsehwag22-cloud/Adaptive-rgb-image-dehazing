"""Compare the PYNQ PL path against the PS reference on one image.

Without --input, a deterministic synthetic RGB scene is used. This is intended
to run on the PYNQ-Z2 after installing the generated overlay and Python files.
"""

import argparse
from pathlib import Path
import time

import numpy as np

from dehazing.core import dehaze_image, read_rgb
from pynq_accel import PynqE51PixelAccelerator
from run_e51 import E3E_CONFIG, apply_e51


def synthetic_rgb(height=120, width=180):
    """Build a repeatable RGB scene with gradients, texture, and a bright area."""
    y, x = np.mgrid[0:height, 0:width].astype(np.float32)
    xf = x / max(1, width - 1)
    yf = y / max(1, height - 1)
    texture = 0.025 * np.sin(x * 0.23) * np.cos(y * 0.17)
    red = 0.12 + 0.55 * xf + 0.15 * yf + texture
    green = 0.16 + 0.38 * yf + 0.12 * xf - texture
    blue = 0.22 + 0.42 * (1.0 - xf) + 0.10 * yf + 0.5 * texture
    rgb = np.stack((red, green, blue), axis=2)
    rgb[: height // 4, :] = np.clip(rgb[: height // 4, :] + 0.32, 0.0, 1.0)
    return np.clip(rgb * 255.0 + 0.5, 0, 255).astype(np.uint8)


def difference(reference, accelerated):
    delta = np.abs(
        np.asarray(reference, dtype=np.float32)
        - np.asarray(accelerated, dtype=np.float32)
    )
    return float(np.max(delta)), float(np.mean(delta))


def main():
    parser = argparse.ArgumentParser(
        description="Compare E5.1 PL accelerator output with the PS reference."
    )
    parser.add_argument(
        "--overlay", required=True, type=Path,
        help="PYNQ bitstream, with the matching .hwh file beside it.",
    )
    parser.add_argument(
        "--input", type=Path,
        help="Optional image to compare; a synthetic scene is used by default.",
    )
    parser.add_argument(
        "--tolerance", type=float, default=2.0e-4,
        help="Maximum allowed absolute error for each float output.",
    )
    args = parser.parse_args()

    if args.tolerance <= 0:
        parser.error("--tolerance must be positive")
    if args.input is not None:
        rgb = read_rgb(args.input)
        image_label = str(args.input)
    else:
        rgb = synthetic_rgb()
        image_label = "generated synthetic RGB scene"

    print("Image: {} ({}x{})".format(image_label, rgb.shape[1], rgb.shape[0]))
    accelerator = PynqE51PixelAccelerator(args.overlay)
    try:
        start = time.perf_counter()
        ps = dehaze_image(rgb, E3E_CONFIG)
        ps_seconds = time.perf_counter() - start

        start = time.perf_counter()
        pl = dehaze_image(rgb, E3E_CONFIG, pixel_accelerator=accelerator)
        pl_seconds = time.perf_counter() - start

        ps_e51, ps_alpha = apply_e51(rgb, ps["dehazed"])
        pl_e51, pl_alpha = apply_e51(rgb, pl["dehazed"])
        comparisons = (
            ("atmospheric map", ps["atmospheric_map"], pl["atmospheric_map"]),
            ("raw transmission", ps["transmission_map_raw"], pl["transmission_map_raw"]),
            ("guided transmission", ps["transmission_map"], pl["transmission_map"]),
            ("E3-E reconstructed image", ps["dehazed"], pl["dehazed"]),
            ("E5.1 alpha map", ps_alpha, pl_alpha),
            ("final E5.1 image", ps_e51, pl_e51),
        )

        passed = True
        for name, reference, actual in comparisons:
            maximum, mean = difference(reference, actual)
            item_passed = maximum <= args.tolerance
            passed = passed and item_passed
            print(
                "{}: max_abs={:.8g}, mean_abs={:.8g} [{}]".format(
                    name, maximum, mean, "PASS" if item_passed else "FAIL"
                )
            )

        print("PS time: {:.3f}s".format(ps_seconds))
        print("PS+PL time: {:.3f}s".format(pl_seconds))
        print("Tolerance: {:.8g}".format(args.tolerance))
        if not passed:
            raise SystemExit(1)
        print("PYNQ E5.1 PL comparison passed.")
    finally:
        accelerator.close()


if __name__ == "__main__":
    main()
