"""Evaluate saved dehazing results with the board-supported full-reference metrics.

Metric definitions follow evaluation/metrics/evaluate_extended.py from the
source project. CIE76 Delta E and spatial S-CIELAB are reported separately.
FSIM is deliberately omitted. Requires NumPy, OpenCV, scikit-image and SciPy.
"""

import argparse
import csv
from pathlib import Path

import cv2
import numpy as np


IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff", ".webp"}
DEFAULT_SAMPLES_PER_DEGREE = 60.0

# Zhang-Wandell / Poirson-Wandell opponent transform and published
# pattern-colour separable Gaussian-mixture filters used by the source repo.
XYZ_TO_OPPONENT = np.array([
    [278.7336, 721.8031, -106.5520],
    [-448.7736, 289.8056, 77.1569],
    [85.9513, -589.9859, 501.1089],
], dtype=np.float64) / 1000.0
OPPONENT_TO_XYZ = np.linalg.inv(XYZ_TO_OPPONENT)
SCIELAB_FILTERS = (
    ((0.0500, 1.003270), (0.2250, 0.114416), (7.0000, -0.117686)),
    ((0.0685, 0.616725), (0.8260, 0.383275)),
    ((0.0920, 0.567885), (0.6451, 0.432115)),
)


def read_rgb(path):
    bgr = cv2.imread(str(path), cv2.IMREAD_COLOR)
    if bgr is None:
        raise ValueError("Could not read image: {}".format(path))
    return cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)


def _normalise_stem(stem):
    """Use the source project's normalized filename pairing conventions."""
    import re
    name = stem.lower().strip()
    patterns = (r"^(hazy|haze|gt|clear|groundtruth|ground_truth)[_\- ]*",
                r"[_\- ]*(hazy|haze|gt|clear|groundtruth|ground_truth)$")
    previous = None
    while previous != name:
        previous = name
        for pattern in patterns:
            name = re.sub(pattern, "", name)
    return re.sub(r"[^a-z0-9]+", "", name)


def image_map(folder, remove_prefix="", remove_suffix="", require_suffix=False):
    result = {}
    for path in sorted(Path(folder).rglob("*")):
        if not path.is_file() or path.suffix.lower() not in IMAGE_EXTENSIONS:
            continue
        stem = path.stem
        if require_suffix and remove_suffix and not stem.endswith(remove_suffix):
            continue
        if remove_prefix and stem.startswith(remove_prefix):
            stem = stem[len(remove_prefix):]
        if remove_suffix and stem.endswith(remove_suffix):
            stem = stem[:-len(remove_suffix)]
        key = _normalise_stem(stem)
        if key in result:
            raise ValueError("Ambiguous normalized image key {!r} in {}".format(key, folder))
        result[key] = path
    return result


def _as_srgb01(image):
    arr = np.asarray(image, dtype=np.float64)
    if arr.ndim != 3 or arr.shape[2] != 3 or not np.all(np.isfinite(arr)):
        raise ValueError("S-CIELAB expects a finite HxWx3 RGB image.")
    if arr.size and np.max(arr) > 1.0:
        arr = arr / 255.0
    return np.clip(arr, 0.0, 1.0)


def _filter_opponent_channel(channel, mixture, samples_per_degree):
    from scipy.ndimage import gaussian_filter

    result = np.zeros(channel.shape, dtype=np.float64)
    for halfwidth_deg, weight in mixture:
        sigma_px = halfwidth_deg * samples_per_degree / np.sqrt(2.0)
        component = (channel if sigma_px < 1e-8 else
                     gaussian_filter(channel, sigma=sigma_px, mode="reflect", truncate=4.0))
        result += weight * component
    return result


def scielab_mean_delta_e(reference, prediction,
                         samples_per_degree=DEFAULT_SAMPLES_PER_DEGREE):
    """Mean pixelwise Zhang-Wandell S-CIELAB DeltaE*ab; lower is better."""
    from skimage.color import rgb2xyz, xyz2lab, deltaE_cie76

    ref = _as_srgb01(reference)
    pred = _as_srgb01(prediction)
    if ref.shape != pred.shape:
        raise ValueError("Reference and prediction dimensions differ.")
    if not np.isfinite(samples_per_degree) or samples_per_degree <= 0:
        raise ValueError("samples_per_degree must be a positive finite number.")

    ref_opp = rgb2xyz(ref) @ XYZ_TO_OPPONENT.T
    pred_opp = rgb2xyz(pred) @ XYZ_TO_OPPONENT.T
    ref_filtered = np.empty_like(ref_opp)
    pred_filtered = np.empty_like(pred_opp)
    for channel, mixture in enumerate(SCIELAB_FILTERS):
        ref_filtered[..., channel] = _filter_opponent_channel(
            ref_opp[..., channel], mixture, float(samples_per_degree))
        pred_filtered[..., channel] = _filter_opponent_channel(
            pred_opp[..., channel], mixture, float(samples_per_degree))

    ref_xyz = ref_filtered @ OPPONENT_TO_XYZ.T
    pred_xyz = pred_filtered @ OPPONENT_TO_XYZ.T
    ref_lab = xyz2lab(ref_xyz, illuminant="D65", observer="2")
    pred_lab = xyz2lab(pred_xyz, illuminant="D65", observer="2")
    return float(np.mean(deltaE_cie76(ref_lab, pred_lab), dtype=np.float64))


def calculate_metrics(reference, prediction,
                      samples_per_degree=DEFAULT_SAMPLES_PER_DEGREE):
    """Calculate metrics with the same libraries and defaults as the source."""
    from scipy.ndimage import sobel
    from skimage.color import deltaE_cie76, rgb2gray, rgb2lab
    from skimage.metrics import peak_signal_noise_ratio, structural_similarity

    if reference.shape != prediction.shape:
        raise ValueError("Reference and prediction dimensions differ.")

    psnr = float(peak_signal_noise_ratio(reference, prediction, data_range=255))
    try:
        # `channel_axis` is the current scikit-image spelling. Older releases
        # on PYNQ 2.7 accept `multichannel` instead and otherwise treat RGB as
        # a 3-D grayscale volume, producing a misleading win_size error.
        ssim = float(structural_similarity(
            reference, prediction, channel_axis=2, data_range=255))
    except ValueError as exc:
        if "win_size exceeds image extent" not in str(exc):
            raise
        ssim = float(structural_similarity(
            reference, prediction, multichannel=True, data_range=255))
    ref_float = reference.astype(np.float32) / 255.0
    pred_float = prediction.astype(np.float32) / 255.0
    ref_lab, pred_lab = rgb2lab(ref_float), rgb2lab(pred_float)
    delta_e = float(np.mean(deltaE_cie76(ref_lab, pred_lab)))
    s_cielab_delta_e = scielab_mean_delta_e(
        reference, prediction, samples_per_degree=samples_per_degree)

    ref_gray, pred_gray = rgb2gray(ref_float), rgb2gray(pred_float)
    ref_edges = np.hypot(sobel(ref_gray, axis=1), sobel(ref_gray, axis=0))
    pred_edges = np.hypot(sobel(pred_gray, axis=1), sobel(pred_gray, axis=0))
    ref_flat, pred_flat = ref_edges.ravel(), pred_edges.ravel()
    epi = (float(np.corrcoef(ref_flat, pred_flat)[0, 1])
           if np.std(ref_flat) > 0 and np.std(pred_flat) > 0 else float("nan"))
    mean_ref_edge = float(np.mean(ref_edges))
    edge_retention = (float(np.mean(pred_edges) / mean_ref_edge)
                      if mean_ref_edge > 1e-8 else float("nan"))

    diff = prediction.astype(np.float64) - reference.astype(np.float64)
    return {
        "psnr_db": psnr,
        "ssim": ssim,
        "cie76_delta_e": delta_e,
        "s_cielab_delta_e": s_cielab_delta_e,
        "epi": epi,
        "edge_retention": edge_retention,
        "mse": float(np.mean(diff * diff)),
        "mae": float(np.mean(np.abs(diff))),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", required=True, type=Path, help="Folder containing saved result images")
    parser.add_argument("--clear", required=True, type=Path, help="Folder containing clear references")
    parser.add_argument("--csv", required=True, type=Path, help="Output CSV path")
    parser.add_argument("--result-prefix", default="", help="Optional prefix to remove from result stems")
    parser.add_argument("--result-suffix", default="_dehazed", help="Suffix identifying result images")
    parser.add_argument("--clear-prefix", default="", help="Optional prefix to remove from clear stems")
    parser.add_argument("--clear-suffix", default="", help="Optional suffix to remove from clear stems")
    parser.add_argument(
        "--samples-per-degree", type=float, default=DEFAULT_SAMPLES_PER_DEGREE,
        help="S-CIELAB viewing-scale setting in image samples per visual degree (default: 60).",
    )
    args = parser.parse_args()

    results = image_map(args.results, args.result_prefix, args.result_suffix, require_suffix=True)
    clear = image_map(args.clear, args.clear_prefix, args.clear_suffix)
    missing = sorted(set(results) - set(clear))
    unmatched_clear = sorted(set(clear) - set(results))
    if missing:
        raise SystemExit("No clear-reference match for result(s): {}".format(", ".join(missing[:10])))
    if unmatched_clear:
        print("Unmatched clear references: {}".format(len(unmatched_clear)))
    if not results:
        raise SystemExit("No images matching result suffix {!r} under {}".format(args.result_suffix, args.results))

    rows = []
    fields = ["image", "prediction_image", "ground_truth_image", "width", "height",
              "psnr_db", "ssim", "cie76_delta_e", "s_cielab_delta_e",
              "epi", "edge_retention", "mse", "mae", "s_cielab_samples_per_degree"]
    for index, key in enumerate(sorted(results), 1):
        pred_path, ref_path = results[key], clear[key]
        prediction, reference = read_rgb(pred_path), read_rgb(ref_path)
        if prediction.shape != reference.shape:
            print("SKIP {}: prediction {} vs reference {}".format(
                pred_path.name, prediction.shape, reference.shape), flush=True)
            continue
        metrics = calculate_metrics(
            reference, prediction, samples_per_degree=args.samples_per_degree)
        row = {"image": key, "prediction_image": pred_path.name, "ground_truth_image": ref_path.name,
               "width": prediction.shape[1], "height": prediction.shape[0], **metrics,
               "s_cielab_samples_per_degree": args.samples_per_degree}
        rows.append(row)
        print("[{}/{}] {} PSNR={:.4f} SSIM={:.6f} CIE76={:.5f} S-CIELAB={:.5f} EPI={:.6f} Edge={:.6f}".format(
            index, len(results), key, metrics["psnr_db"], metrics["ssim"],
            metrics["cie76_delta_e"], metrics["s_cielab_delta_e"],
            metrics["epi"], metrics["edge_retention"]), flush=True)

    if not rows:
        raise SystemExit("No dimension-matched pairs were evaluated.")
    args.csv.parent.mkdir(parents=True, exist_ok=True)
    with args.csv.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
        averages = {}
        for name in fields[5:-1]:
            values = np.asarray([row[name] for row in rows], dtype=np.float64)
            finite = values[np.isfinite(values)]
            averages[name] = float(np.mean(finite)) if finite.size else float("nan")
        writer.writerow({"image": "MEAN", **averages,
                         "s_cielab_samples_per_degree": args.samples_per_degree})
    print("Evaluated {} paired image(s); saved {}".format(len(rows), args.csv))


if __name__ == "__main__":
    main()
