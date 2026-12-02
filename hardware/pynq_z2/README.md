# PYNQ-Z2 Hardware Implementation

This directory contains the FPGA implementation and board-side runtime for the E5.1 image-dehazing project.

## What is included

- `PYNQ_Z2_Test_New/` — Vivado project (`.xpr` and `.srcs` block-design/source files), the HLS C++ source, HLS IP repository, and the PYNQ runtime/demo files.
- `PYNQ_Z2_Test_New/pynq_app/hls/src/e51_pixel_core.cpp` — pixel-processing accelerator source used to generate the custom HLS IP.
- `PYNQ_Z2_Test_New/pynq_app/deploy/overlay/` — deployable PYNQ overlay bitstream (`.bit`) and matching hardware handoff (`.hwh`). Keep these two files together.
- `PYNQ_Z2_Test_New/pynq_app/deploy/run_e51.py` and `pynq_accel.py` — board-side image processing and accelerator control.
- `PYNQ_Z2_Test_New/pynq_app/deploy/expo_demo/` — board service and laptop-facing demo service.
- `reports/` — selected routed Vivado timing, utilization, power and DRC reports, plus HLS synthesis reports.
- `docs/` — supporting hardware results document, when provided.
- `HARDWARE_IMPLEMENTATION_README.md` — longer implementation notes supplied with the project files.

## Design flow

The Zynq Processing System on the PYNQ-Z2 handles image/file input, runtime control and communication with the accelerator. The programmable logic contains the custom E5.1 HLS pixel-processing IP connected to the Zynq through AXI interfaces. The board runtime loads the overlay and sends image data to the hardware path; the processed image is returned for display or saving.

The CNN classifier is part of the board-side software pipeline. Its presence in this package does not mean that the classifier itself is an FPGA accelerator.

## Opening and rebuilding

Open `PYNQ_Z2_Test_New/PYNQ_Z2_Test_New.xpr` in Vivado to inspect the block design, constraints and HDL sources. The HLS source and packaged IP are under `PYNQ_Z2_Test_New/pynq_app/hls/`. The board runtime and demo are under `PYNQ_Z2_Test_New/pynq_app/deploy/`.

The build script is `PYNQ_Z2_Test_New/pynq_app/hls/build_overlay.tcl`. It references the included HLS IP repository at `PYNQ_Z2_Test_New/pynq_app/hls/ip_repo/`. Rebuilding can regenerate outputs; the committed `reports/` directory preserves the selected reports from the supplied implementation run.

## Scope and reproducibility

This is a source snapshot plus the supplied deployable overlay and selected reports. Vivado may regenerate derived products when opening or rebuilding the project. Dataset archives, dataset images, temporary logs, caches and full Vivado run directories are intentionally excluded. For published performance claims, report the values from the included routed reports and state the tool version, clock constraints and board conditions used for that run.
