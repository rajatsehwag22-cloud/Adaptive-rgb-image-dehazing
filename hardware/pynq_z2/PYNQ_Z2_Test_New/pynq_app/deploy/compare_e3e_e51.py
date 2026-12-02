"""Compare saved E3-E and E5.1 images using the source project's metrics.

FSIM is intentionally omitted. The metric formulas and library defaults are
shared with evaluate_dataset.py and the GitHub evaluation implementation.
"""

import argparse
import csv
from pathlib import Path

import numpy as np

from evaluate_dataset import calculate_metrics, image_map, read_rgb


METRICS = ("psnr_db", "ssim", "cie76_delta_e", "epi", "edge_retention")
HIGHER_IS_BETTER = {"psnr_db", "ssim", "epi"}
DISPLAY = {
    "psnr_db": "PSNR_dB",
    "ssim": "SSIM",
    "cie76_delta_e": "CIE76_DeltaE",
    "epi": "EPI",
    "edge_retention": "Edge_Retention",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", required=True, type=Path,
                        help="Folder containing both *_e3e.png and *_dehazed.png")
    parser.add_argument("--clear", required=True, type=Path,
                        help="Folder containing paired clear reference images")
    parser.add_argument("--csv", required=True, type=Path,
                        help="Per-image E3-E vs E5.1 CSV output")
    parser.add_argument("--summary-csv", type=Path,
                        help="Summary CSV (default: <csv stem>_summary.csv)")
    args = parser.parse_args()

    e3e = image_map(args.results, remove_suffix="_e3e", require_suffix=True)
    e51 = image_map(args.results, remove_suffix="_dehazed", require_suffix=True)
    clear = image_map(args.clear)
    keys = sorted(set(e3e) & set(e51) & set(clear))
    missing = sorted((set(e3e) | set(e51)) - set(clear))
    if missing:
        raise SystemExit("No clear-reference match for: {}".format(", ".join(missing[:10])))
    if not keys:
        raise SystemExit("No complete E3-E/E5.1/reference triplets found.")

    rows = []
    for index, key in enumerate(keys, 1):
        ref_path = clear[key]
        reference = read_rgb(ref_path)
        outputs = {}
        valid = True
        for label, mapping in (("E3E", e3e), ("E5_1", e51)):
            path = mapping[key]
            image = read_rgb(path)
            if image.shape != reference.shape:
                print("SKIP {}: dimensions differ from {}".format(path.name, ref_path.name), flush=True)
                valid = False
                break
            outputs[label] = (path, calculate_metrics(reference, image))
        if not valid:
            continue
        row = {"image": key, "ground_truth_image": ref_path.name,
               "E3E_image": outputs["E3E"][0].name, "E5_1_image": outputs["E5_1"][0].name}
        for metric in METRICS:
            left = outputs["E3E"][1][metric]
            right = outputs["E5_1"][1][metric]
            row["E3E_" + metric] = left
            row["E5_1_" + metric] = right
            row["delta_" + metric] = right - left
        rows.append(row)
        print("[{}/{}] {} evaluated".format(index, len(keys), key), flush=True)

    if not rows:
        raise SystemExit("No size-matched image triplets were evaluated.")

    fields = ["image", "ground_truth_image", "E3E_image", "E5_1_image"]
    for metric in METRICS:
        fields.extend(("E3E_" + metric, "E5_1_" + metric, "delta_" + metric))
    args.csv.parent.mkdir(parents=True, exist_ok=True)
    with args.csv.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

    summary_path = args.summary_csv or args.csv.with_name(args.csv.stem + "_summary.csv")
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_fields = ["metric", "E3E_mean", "E5_1_mean", "change_E5_1_minus_E3E",
                      "preferred_direction", "E5_1_better_pairs", "valid_pairs"]
    with summary_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=summary_fields)
        writer.writeheader()
        for metric in METRICS:
            left = np.asarray([row["E3E_" + metric] for row in rows], dtype=np.float64)
            right = np.asarray([row["E5_1_" + metric] for row in rows], dtype=np.float64)
            direction = "higher" if metric in HIGHER_IS_BETTER else ("lower" if metric == "cie76_delta_e" else "interpret with care")
            better = int(np.sum(right > left)) if direction == "higher" else (
                int(np.sum(right < left)) if direction == "lower" else "")
            writer.writerow({
                "metric": DISPLAY[metric],
                "E3E_mean": float(np.mean(left)),
                "E5_1_mean": float(np.mean(right)),
                "change_E5_1_minus_E3E": float(np.mean(right - left)),
                "preferred_direction": direction,
                "E5_1_better_pairs": better,
                "valid_pairs": len(rows),
            })
    print("Per-image comparison: {}".format(args.csv))
    print("Mean comparison:      {}".format(summary_path))


if __name__ == "__main__":
    main()
