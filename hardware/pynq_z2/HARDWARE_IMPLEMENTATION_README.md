# PYNQ-Z2 Hardware Implementation

This document describes the hardware implementation of the E5.1 adaptive RGB image-dehazing project on the PYNQ-Z2. It covers the Vivado design, HLS accelerator, processor-to-FPGA interfaces, build outputs, and PYNQ runtime.

## 1. Hardware platform

| Item | Configuration |
|---|---|
| Board | PYNQ-Z2 |
| SoC | Zynq-7000 XC7Z020 (`xc7z020clg400-1`) |
| Programmable logic clock | 100 MHz (`FCLK_CLK0`, 10 ns period) |
| Vivado project build | Vivado 2025.2 |
| HLS clock target | 10 ns; 12% clock uncertainty configured |
| Memory | Board DDR3, accessed by the PS and the PL accelerator |

The design is a processor/FPGA co-design. The ARM processing system (PS) runs PYNQ, Python, and OpenCV. A custom Vitis HLS core in the programmable logic (PL) accelerates selected per-pixel calculations. The entire E5.1 algorithm is not implemented in PL.

## 2. Processing partition

### Processing system (PS)

The PYNQ Python pipeline performs image decoding and validation, resizing, 5 x 5 dark-channel calculation, atmospheric-light candidate selection, guided-filter refinement, E5.1 confidence-map and adaptive-alpha processing, smoothing, final blending, file handling, and optional metrics or classifier operations.

### Programmable logic (PL)

The HLS IP `e51_pixel_core` provides two operations:

1. **Mode 0 — atmospheric map and raw transmission:** For each pixel, the core forms an adaptive atmospheric-light map using the far/near atmospheric-light candidates supplied by the PS. It calculates a raw transmission estimate using luminance, normalized colour ratios, the configured gamma value of 2.0, and fixed omega.
2. **Mode 1 — image reconstruction:** The core uses the PS-refined transmission map and atmospheric map to reconstruct image radiance. It clips output values to [0, 1] and applies the configured fixed E3-E chroma-preservation blend (strength 0.40).

The PS performs guided filtering between the two PL operations. It also performs the remaining E5.1 confidence, alpha, smoothing, and final blending stages. Adaptive omega is not implemented in the HLS core; the selected configuration uses fixed omega.

## 3. Image and buffer representation

Image data is supplied to the HLS core in row-major RGB order as `float32` values in the range [0, 1]. The atmospheric map is three-channel RGB `float32`; the raw or refined transmission map is one-channel `float32`; and the output is three-channel RGB `float32`.

PYNQ allocates contiguous DDR buffers for the input RGB image, atmospheric map, transmission map, and output image. The runtime synchronizes these buffers between the processor and the PL before and after each accelerator operation.

## 4. HLS IP and interfaces

The HLS top function is `e51_pixel_core` in `pynq_app/hls/src/e51_pixel_core.cpp`.

- An **AXI4-Lite control interface** (`s_axi_control`) receives dimensions, mode, scalar parameters, and buffer addresses, and exposes start/status control.
- An **AXI4 memory-mapped master interface** (`m_axi_gmem`) reads input arrays and writes output arrays in DDR through the PS high-performance port.
- The HLS memory interface is configured for burst transfers with a maximum burst length of 64 beats.
- Pixel loops include an HLS pipeline directive targeting an initiation interval of one. This is a synthesis directive, not a measured end-to-end image frame rate.

The deployed block design uses memory-mapped AXI and SmartConnect interconnects. It does not use an AXI DMA streaming IP.

## 5. Vivado block design

The active Vivado project is `PYNQ_Z2_Test_New/PYNQ_Z2_Test_New.xpr`. Its block design is `pynq_system`.

| Block or signal | Function |
|---|---|
| `processing_system7_0` | Zynq PS; runs PYNQ software and provides clock/reset and DDR access |
| `e51_pixel_core_0` | HLS accelerator instance in the PL |
| `axi_control_smc` | Connects the PS control master to the HLS AXI4-Lite control port |
| `axi_memory_smc` | Connects the HLS memory master to the PS high-performance port |
| `M_AXI_GP0` | PS-to-PL control path, via `axi_control_smc` to `s_axi_control` |
| `m_axi_gmem` | HLS memory path, via `axi_memory_smc` to PS `S_AXI_HP0` |
| `FCLK_CLK0` | 100 MHz clock supplied by the PS to the HLS core and interconnects |
| `FCLK_RESET0_N` | Active-low reset supplied by the PS to the HLS core and interconnects |

## 6. Vivado and HLS build flow

The HLS configuration is in `pynq_app/hls/hls_config.cfg`. It targets `xc7z020clg400-1`, selects `e51_pixel_core` as the top function, targets a 10 ns clock, and packages the result as an IP Catalog core.

The integration and overlay-generation script is `pynq_app/hls/build_overlay.tcl`. Its main actions are:

1. Open the Vivado project and add the synthesized HLS IP repository to the IP catalog.
2. Upgrade the Zynq processing-system IP for the current Vivado release and enable PS `S_AXI_HP0`.
3. Add the HLS core and control and memory SmartConnect blocks to the block design if they are not already present.
4. Connect PS `M_AXI_GP0` to HLS `s_axi_control` through the control SmartConnect.
5. Connect HLS `m_axi_gmem` to PS `S_AXI_HP0` through the memory SmartConnect.
6. Connect the PS clock and reset to the accelerator and interconnects, assign addresses, validate the block design, and generate the HDL wrapper.
7. Run synthesis and implementation through bitstream generation.
8. Export the bitstream and hardware platform and copy the matching hardware handoff file into the overlay output directory.

The source project was originally saved with Vivado 2018.2. The current integration flow upgrades its processing-system IP and builds with Vivado 2025.2.

## 7. PYNQ runtime

The board-side Python runtime is in `pynq_app/deploy/`:

- `run_e51.py` runs image-level E5.1 processing and calls the PL accelerator at the supported stages.
- `pynq_accel.py` loads the overlay, allocates and synchronizes DDR buffers, writes accelerator parameters and buffer addresses, starts the core, waits for completion, and returns output data to the PS.
- `dehazing/` contains the software dehazing pipeline used by the runner.
- `overlay/pynq_system.bit` programs the PL; the matching `overlay/pynq_system.hwh` describes the IP and address map to PYNQ. Keep these files together and from the same build.
- `overlay/pynq_system.xsa` is the exported Vivado hardware platform.

The expo service in `pynq_app/deploy/expo_demo/` accepts one still image at a time, invokes the existing E5.1 runner on the board, and returns the result to the laptop page. It bypasses optional CNN classification and is not a continuous live-video implementation.

## 8. Implementation evidence

The repository contains implementation reports for the integrated design:

- `PYNQ_Z2_Test_New/PYNQ_Z2_Test_New.runs/impl_1/pynq_system_wrapper_utilization_placed.rpt`
- `PYNQ_Z2_Test_New/PYNQ_Z2_Test_New.runs/impl_1/pynq_system_wrapper_timing_summary_routed.rpt`

The placed utilization report records 10,534 Slice LUTs, 13,894 Slice Registers, 1.5 Block RAM tiles, and 20 DSPs. The routed timing summary reports the 100 MHz FPGA clock with WNS 0.886 ns and TNS 0 ns. These figures describe the integrated design's implementation reports; they do not imply that the entire dehazing algorithm executes in hardware or establish application throughput.

## 9. Build and deployment artifacts

| Artifact | Purpose |
|---|---|
| `PYNQ_Z2_Test_New/PYNQ_Z2_Test_New.xpr` | Main Vivado project |
| `PYNQ_Z2_Test_New/PYNQ_Z2_Test_New.srcs/sources_1/bd/pynq_system/pynq_system.bd` | Vivado block design |
| `PYNQ_Z2_Test_New/pynq_app/hls/src/e51_pixel_core.cpp` | HLS accelerator source |
| `PYNQ_Z2_Test_New/pynq_app/hls/hls_config.cfg` | HLS target, clock, and IP packaging configuration |
| `PYNQ_Z2_Test_New/pynq_app/hls/build_overlay.tcl` | Vivado integration and overlay build script |
| `PYNQ_Z2_Test_New/pynq_app/deploy/overlay/pynq_system.bit` | PYNQ PL bitstream |
| `PYNQ_Z2_Test_New/pynq_app/deploy/overlay/pynq_system.hwh` | PYNQ hardware metadata matching the bitstream |
| `PYNQ_Z2_Test_New/pynq_app/deploy/overlay/pynq_system.xsa` | Exported hardware platform |

## 10. Scope and limitations

- This is a hybrid PS/PL still-image implementation. Several important E5.1 image-processing operations remain software stages on the PS.
- The optional CNN classifier is software-side; it is not part of `e51_pixel_core`.
- The expo demonstration captures and processes one photo at a time. Smooth video and real-time end-to-end throughput are not implemented or claimed.
- The HLS core uses the selected fixed parameters, including gamma 2.0, fixed omega, and fixed E3-E chroma blend strength 0.40.
- Do not confuse this active `PYNQ_Z2_Test_New` implementation with the separate `PYNQ_E51_Dehazing` design. The separate design has DMA/FIFO plumbing but does not contain this E5.1 HLS core.
