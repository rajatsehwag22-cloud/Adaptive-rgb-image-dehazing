# Adaptive RGB Image Dehazing E5.1 on PYNQ-Z2

This folder contains the selected GitHub E5.1 still-image pipeline adapted for a PYNQ-Z2. The upstream repository is a Python research project and does not include an FPGA implementation. This PYNQ project adds a custom HLS pixel accelerator while preserving the selected Python algorithm on the PS where its operations are more suitable. The source was reviewed against upstream main at commit `5c540201ecd7ca311bf80145123192491009f6e6` (2026-11-18).

## Methods included

`run_e51.py` exposes the three useful source-project comparison modes:

| `--method` | Behavior |
|---|---|
| `paper-baseline` | Original baseline `DehazeConfig()` settings. |
| `e3e` | Selected E3-E configuration used by the canonical E5.1 comparison (guided-filter radius 20, epsilon 0.001). |
| `e5.1` | E3-E followed by the GitHub confidence-guided adaptive RGB chroma blend. This is the default. |

The E5.1 alpha-map equations and constants follow the source runner. The HLS core only accelerates the per-pixel atmospheric map/transmission and reconstruction/E3-E chroma stages. Dataset resizing, airlight selection, guided filtering, E5.1 confidence/alpha smoothing, and image files remain on the PS. The selected modes use gamma 2.0 and fixed omega; adaptive omega is not implemented in the HLS core.

## Run one image on the board

Use the PL accelerator by default with the matching bitstream and `.hwh` metadata beside each other:

```bash
python3 run_e51.py --input /path/to/hazy.png --output /path/to/results --overlay overlay/pynq_system.bit --method e5.1 --debug
```

`--debug` saves the E3-E reference (`_e3e.png`) and E5.1 alpha map (`_alpha.png`) in addition to the final `_dehazed.png`. Choose `paper-baseline` or `e3e` to run those comparisons. Omit `--overlay` for the all-PS software reference.

## Optional CNN classification and routing

The upstream HazeCNN is available as an optional board-side PS feature. PYNQ does not need PyTorch: `classifier/haze_cnn_numpy.py` runs the same small CNN with NumPy/OpenCV, and `classifier/haze_cnn_weights.npz` contains weights exported from the local `best_haze_CNN.pth` checkpoint. It resizes each input to 128×128 RGB, computes a haze score, then applies the source fuzzy memberships to assign CLEAR, UNCERTAIN, or HAZY.

Use `--classify` with E5.1 to route a dataset or image folder:

```bash
python3 run_e51.py --input /path/to/hazy_images --output /path/to/routed_results --method e5.1 --overlay overlay/pynq_system.bit --classify
```

CLEAR images bypass dehazing. HAZY and UNCERTAIN images run E5.1; when an overlay is provided, its supported pixel operations run on the PL. The run writes `classification_results.csv` with each score, fuzzy memberships, decision, and action. Without `--classify`, the previous direct E5.1 behavior is unchanged. The laptop-camera expo page intentionally uses this direct path, as its one-photo demonstration does not need a classifier decision.

The CNN itself runs on the PS CPU, not in the PL. The `.npz` file was generated from the locally available checkpoint whose saved validation accuracy is 92.33%; that is checkpoint metadata, not a new independent board accuracy measurement. Training still requires a PyTorch workstation; it is not needed to run the packaged inference checkpoint. To export a replacement checkpoint, use `classifier/export_numpy_checkpoint.py` in the source repository.

For a multi-image PL run, use a fresh process per image to avoid contiguous DMA allocation failures on the PYNQ image:

```bash
python3 run_e51_batch_isolated.py --input /path/to/hazy_images --output /path/to/results --method e5.1 --debug
```

The batch runner recurses through input subfolders and preserves their relative paths in the output.

## Evaluate with the GitHub metric definitions (FSIM intentionally omitted)

`evaluate_dataset.py` computes six full-reference metrics: PSNR, SSIM, CIE76 Delta E, spatial S-CIELAB Delta E, EPI, and edge retention. MSE and MAE are also included as diagnostics. CIE76 and S-CIELAB are distinct columns: CIE76 is pointwise Lab colour difference, while S-CIELAB applies the source project's Zhang-Wandell opponent-channel spatial filtering before the Lab difference. S-CIELAB defaults to 60 image samples per visual degree; this is an explicit assumed viewing scale, not a calibrated property of the board display. Record and calibrate it for reproducible perceptual comparisons. Pass `--samples-per-degree` to use another documented value.

The latest GitHub project describes ten metrics overall. FSIM remains intentionally deferred as requested; MS-SSIM, BRISQUE, NIQE, and PIQE are not computed by this PYNQ evaluator. Do not label the board CSV as the complete ten-metric evaluation.

For source-compatible values, run evaluation on a workstation with `requirements-metrics.txt`. The PYNQ image does not need these evaluation packages to dehaze images. The evaluator filters results by the requested suffix, pairs by normalized filename, and skips size-mismatched pairs rather than silently resizing them.

Create one per-image and one average comparison report for E3-E and E5.1:

```bash
python compare_e3e_e51.py --results /path/to/e51_results --clear /path/to/ihaze_gt --csv /path/to/i_haze_comparison.csv
```

For a single method, use `evaluate_dataset.py`. For example, E5.1 uses the default suffix and E3-E uses `--result-suffix _e3e`:

```bash
python evaluate_dataset.py --results /path/to/e51_results --clear /path/to/ihaze_gt --csv /path/to/i_haze_e51_metrics.csv
python evaluate_dataset.py --results /path/to/e51_results --clear /path/to/ihaze_gt --result-suffix _e3e --csv /path/to/i_haze_e3e_metrics.csv
```

FSIM is deliberately omitted from this deployment as requested. PyTorch and PIQ are not installed on the PYNQ-Z2; the optional HazeCNN inference path is implemented with NumPy/OpenCV.

## Current board evidence

- PYNQ-Z2 PL path completed all 45 O-HAZE pairs at a maximum dimension of 800 pixels. Previously recorded PSNR mean: 16.80 dB; median: 16.48 dB; range: 12.37–21.66 dB.
- All 35 I-HAZE pairs were processed at a maximum dimension of 800 pixels. The refreshed board CSV is `i_haze_e51_updated_metrics.csv`; use it as the current board-side result and identify the S-CIELAB samples-per-degree setting when reporting those values.
- The earlier I-HAZE E3-E comparison used a different metric implementation and is preliminary; do not combine its values with the refreshed E5.1 CSV as if they were a matched comparison.
- PL batches use one process per image because a single long-lived process has failed to allocate contiguous DMA buffers when image sizes change.

## Latest upstream project changes and PYNQ compatibility

The upstream contains CNN-based CLEAR/HAZY/UNCERTAIN routing and a full dataset pipeline. Its current README says trained `.pth` checkpoints are not included in the release; this board build uses the locally available checkpoint converted to NumPy arrays. The upstream E5.1 algorithm core is unchanged from the board port; the only difference in `dehazing/core.py` is the `pixel_accelerator` hook that routes supported pixel operations to the PL. The PYNQ run modes continue to use the canonical E3-E guided-filter radius 20 and epsilon 0.001 before E5.1 chroma blending.

CNN inference/routing is now optional on the PYNQ PS through `--classify`; PyTorch is not installed on the board. CNN training and checkpoint changes remain workstation tasks. The direct E5.1 path and expo camera demo do not classify images unless explicitly requested through the batch runner. Training is not needed for inference with the packaged weights.

## Scope and limits

CNN inference is a NumPy/OpenCV software stage on the PS; model training remains off-board. Archived E5.2–E5.4/E6/E7 experiments are not the selected E5.1 method and are not included in the board runtime. The upstream project and this adaptation are still-image pipelines; smooth live video and real-time throughput have not been implemented or claimed.

## Overlay files

- `overlay/pynq_system.bit` — PYNQ-Z2 bitstream
- `overlay/pynq_system.hwh` — matching hardware metadata; keep beside the bitstream
- `overlay/pynq_system.xsa` — Vivado hardware platform export
- `hls/build_overlay.tcl` — script used to recreate the overlay

The separate `PYNQ_E51_Dehazing` Vivado project is not the deployed accelerator. Its design has DMA/FIFO plumbing but no E5.1 HLS core.
