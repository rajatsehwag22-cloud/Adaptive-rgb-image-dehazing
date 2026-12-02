"""Run the selected E5.1 dehazing pipeline on the PYNQ-Z2 PS (CPU).

This is the software reference for the later PS/PL implementation. It keeps
the E5.1 validation configuration and does not import the optional CNN,
training, or metric-evaluation packages.
"""

import argparse
import csv
from pathlib import Path
import time

import cv2
import numpy as np

from dehazing.core import DehazeConfig, dehaze_image, read_rgb, save_rgb, validate_rgb


IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff", ".webp"}

# Match the E3-E reference configuration used by the canonical E5.1 runner.
E3E_CONFIG = DehazeConfig.e3e_selected(
    guided_filter_radius=20,
    guided_filter_eps=1e-3,
)
PAPER_BASELINE_CONFIG = DehazeConfig()


def rgb_chroma(rgb):
    weights = np.asarray([0.299, 0.587, 0.114], dtype=np.float32)
    luminance = np.sum(rgb * weights, axis=2, keepdims=True)
    return rgb - luminance, luminance[..., 0]


def adaptive_alpha_map(input_rgb, e3e_rgb):
    """Build the E5.1 confidence-guided alpha map from the reference runner."""
    src = validate_rgb(input_rgb)
    out = validate_rgb(e3e_rgb)
    if src.shape != out.shape:
        raise ValueError("Input and E3-E images must have matching shapes.")

    c_src, y_src = rgb_chroma(src)
    c_out, _ = rgb_chroma(out)
    disagreement = np.mean(np.abs(c_src - c_out), axis=2)
    disagreement_conf = np.clip(disagreement / 0.15, 0.0, 1.0)

    dark_gate = np.clip((y_src - 0.16) / 0.18, 0.0, 1.0)
    bright_gate = np.clip((0.88 - y_src) / 0.12, 0.0, 1.0)
    luminance_gate = dark_gate * bright_gate
    saturation_gate = np.clip(np.linalg.norm(c_src, axis=2) / 0.20, 0.0, 1.0)

    confidence = disagreement_conf * luminance_gate * (
        0.65 + 0.35 * saturation_gate
    )
    alpha = np.clip(0.40 + 0.20 * (confidence - 0.35), 0.20, 0.60)
    alpha = cv2.GaussianBlur(
        alpha.astype(np.float32), (0, 0), sigmaX=2.0, sigmaY=2.0
    )
    return np.clip(alpha, 0.20, 0.60).astype(np.float32)


def apply_e51(input_rgb, e3e_rgb):
    src = validate_rgb(input_rgb)
    out = validate_rgb(e3e_rgb)
    alpha = adaptive_alpha_map(src, out)[..., None]
    c_src, _ = rgb_chroma(src)
    c_out, y_out = rgb_chroma(out)
    # rgb_chroma returns chroma and luminance; keep E3-E luminance unchanged.
    c_new = (1.0 - alpha) * c_out + alpha * c_src
    return np.clip(y_out[..., None] + c_new, 0.0, 1.0).astype(np.float32), alpha[..., 0]


def collect_images(input_path):
    if input_path.is_file():
        if input_path.suffix.lower() not in IMAGE_EXTENSIONS:
            raise ValueError("Input file is not a supported image.")
        return [(input_path, Path(input_path.name))]
    if not input_path.is_dir():
        raise FileNotFoundError("Input path does not exist: {}".format(input_path))
    files = sorted(
        p for p in input_path.rglob("*")
        if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS
    )
    return [(p, p.relative_to(input_path)) for p in files]


def main():
    parser = argparse.ArgumentParser(
        description="Dehaze one image or a folder using the E5.1 reference pipeline."
    )
    parser.add_argument("--input", required=True, type=Path, help="Image file or directory")
    parser.add_argument("--output", required=True, type=Path, help="Output directory")
    parser.add_argument(
        "--method", choices=("paper-baseline", "e3e", "e5.1"), default="e5.1",
        help="Source-project method to run (default: e5.1).",
    )
    parser.add_argument(
        "--debug", action="store_true",
        help="Also save E3-E reference and E5.1 alpha images.",
    )
    parser.add_argument(
        "--overlay", type=Path,
        help="PYNQ overlay bitfile; omit to run the full reference on the PS.",
    )
    parser.add_argument(
        "--classify", action="store_true",
        help="Optionally run the upstream HazeCNN on the PS and route CLEAR images around E5.1.",
    )
    parser.add_argument(
        "--classifier-weights", type=Path,
        default=Path(__file__).resolve().parent / "classifier" / "haze_cnn_weights.npz",
        help="NumPy checkpoint exported from the upstream HazeCNN .pth file.",
    )
    args = parser.parse_args()

    images = collect_images(args.input)
    if not images:
        raise SystemExit("No supported images found under {}".format(args.input))

    args.output.mkdir(parents=True, exist_ok=True)
    config = PAPER_BASELINE_CONFIG if args.method == "paper-baseline" else E3E_CONFIG
    print("Method: {}".format(args.method))
    if args.method != "paper-baseline":
        print("E3-E configuration: guided filter radius=20, epsilon=0.001")
    print("Images: {}".format(len(images)))

    predictions = {}
    if args.classify:
        if args.method != "e5.1":
            parser.error("--classify routes CLEAR/HAZY images through the E5.1 method; use --method e5.1")
        from classifier.haze_cnn_numpy import classify_image, load_model

        cnn = load_model(args.classifier_weights)
        print("CNN classifier: enabled on the PS (NumPy/OpenCV)")
        classification_rows = []
        for source, relative in images:
            prediction = classify_image(source, cnn)
            label = prediction["classification"]
            action = "BYPASS_CLEAR" if label == "CLEAR" else "DEHAZE_E5_1"
            predictions[relative] = prediction
            memberships = prediction["memberships"]
            classification_rows.append([
                str(relative), "{:.8f}".format(prediction["haze_score"]), label,
                "{:.8f}".format(memberships["clear"]),
                "{:.8f}".format(memberships["uncertain"]),
                "{:.8f}".format(memberships["hazy"]), action,
            ])
            print("CNN {}: {} score={:.4f} -> {}".format(
                relative, label, prediction["haze_score"], action
            ))
        with (args.output / "classification_results.csv").open("w", newline="") as stream:
            writer = csv.writer(stream)
            writer.writerow([
                "image", "haze_score", "classification", "clear_membership",
                "uncertain_membership", "hazy_membership", "action",
            ])
            writer.writerows(classification_rows)
        print("CNN routing details: {}".format(args.output / "classification_results.csv"))

    clear_only = bool(args.classify) and all(
        value["classification"] == "CLEAR" for value in predictions.values()
    )
    accelerator = None
    if args.overlay is not None and not clear_only:
        from pynq_accel import PynqE51PixelAccelerator
        accelerator = PynqE51PixelAccelerator(args.overlay)
        print("PL accelerator: {}".format(args.overlay))
    elif clear_only:
        print("PL accelerator: not loaded; all images were classified CLEAR")
    else:
        print("PL accelerator: disabled (PS reference mode)")

    total_start = time.time()
    try:
        for index, (source, relative) in enumerate(images, 1):
            start = time.time()
            rgb = read_rgb(source)
            prediction = predictions.get(relative)
            if prediction is not None and prediction["classification"] == "CLEAR":
                # save_rgb expects normalized float RGB, whereas read_rgb
                # returns uint8 RGB. Normalize before preserving the bypass.
                result, alpha = validate_rgb(rgb), None
            else:
                e3e = dehaze_image(rgb, config, pixel_accelerator=accelerator)["dehazed"]
                alpha = None
                if args.method == "e5.1":
                    result, alpha = apply_e51(rgb, e3e)
                else:
                    result = e3e

            suffix = "_routed.png" if args.classify else "_dehazed.png"
            target = args.output / relative.parent / (relative.stem + suffix)
            save_rgb(target, result)
            if args.debug and args.method == "e5.1" and alpha is not None:
                save_rgb(args.output / relative.parent / (relative.stem + "_e3e.png"), e3e)
                alpha_u8 = np.clip(alpha * 255.0 + 0.5, 0, 255).astype(np.uint8)
                alpha_path = args.output / relative.parent / (relative.stem + "_alpha.png")
                alpha_path.parent.mkdir(parents=True, exist_ok=True)
                if not cv2.imwrite(str(alpha_path), alpha_u8):
                    raise OSError("Could not save alpha image: {}".format(alpha_path))

            print(
                "[{}/{}] {} -> {} ({:.2f}s, {}x{})".format(
                    index, len(images), source.name,
                    "{} ({})".format(target, prediction["classification"])
                    if prediction is not None else target,
                    time.time() - start, rgb.shape[1], rgb.shape[0]
                ),
                flush=True,
            )
    finally:
        if accelerator is not None:
            accelerator.close()

    print("Completed in {:.2f}s".format(time.time() - total_start))


if __name__ == "__main__":
    main()
