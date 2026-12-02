"""PyTorch-free inference for the project's compact HazeCNN on PYNQ-Z2 PS.

Input preprocessing, network layers, sigmoid score, and fuzzy memberships
follow classifier/predict.py. The CNN runs on the Processing System CPU; it is
not part of the FPGA PL overlay.
"""

import argparse
import csv
from pathlib import Path

import cv2
import numpy as np
from PIL import Image


IMAGE_SIZE = 128
DEFAULT_WEIGHTS = Path(__file__).with_name("haze_cnn_weights.npz")
EXPECTED_KEYS = (
    "conv1.weight", "conv1.bias", "conv2.weight", "conv2.bias",
    "fc1.weight", "fc1.bias", "fc2.weight", "fc2.bias",
)


def load_model(weights_path=DEFAULT_WEIGHTS):
    weights_path = Path(weights_path)
    if not weights_path.is_file():
        raise FileNotFoundError("CNN weights not found: {}".format(weights_path))
    with np.load(str(weights_path), allow_pickle=False) as archive:
        missing = [key for key in EXPECTED_KEYS if key not in archive]
        if missing:
            raise ValueError("CNN weight file is missing: {}".format(", ".join(missing)))
        weights = {key: np.asarray(archive[key], dtype=np.float32) for key in EXPECTED_KEYS}
        image_size = int(archive["meta_image_size"]) if "meta_image_size" in archive else IMAGE_SIZE
    if image_size != IMAGE_SIZE:
        raise ValueError("Expected a {}x{} HazeCNN checkpoint".format(IMAGE_SIZE, IMAGE_SIZE))
    expected_shapes = {
        "conv1.weight": (8, 3, 3, 3), "conv1.bias": (8,),
        "conv2.weight": (16, 8, 3, 3), "conv2.bias": (16,),
        "fc1.weight": (8, 16), "fc1.bias": (8,),
        "fc2.weight": (1, 8), "fc2.bias": (1,),
    }
    for key, shape in expected_shapes.items():
        if weights[key].shape != shape:
            raise ValueError("{} has shape {}, expected {}".format(key, weights[key].shape, shape))
        if not np.all(np.isfinite(weights[key])):
            raise ValueError("{} contains non-finite values".format(key))
    return weights


def _conv2d_same(x, kernel, bias):
    """PyTorch Conv2d cross-correlation, stride=1, padding=1, float32."""
    channels, height, width = x.shape
    out_channels, in_channels, kh, kw = kernel.shape
    if channels != in_channels or kh != 3 or kw != 3:
        raise ValueError("Unexpected convolution dimensions")
    padded = np.pad(x, ((0, 0), (1, 1), (1, 1)), mode="constant")
    y = np.empty((out_channels, height, width), dtype=np.float32)
    for out_ch in range(out_channels):
        acc = np.full((height, width), bias[out_ch], dtype=np.float32)
        for in_ch in range(in_channels):
            # filter2D performs correlation, matching torch Conv2d weights.
            filtered = cv2.filter2D(
                padded[in_ch], cv2.CV_32F, kernel[out_ch, in_ch],
                borderType=cv2.BORDER_CONSTANT,
            )
            acc += filtered[1:-1, 1:-1]
        y[out_ch] = acc
    return y


def predict_haze_score(image_path, weights):
    image = Image.open(str(image_path)).convert("RGB")
    bilinear = getattr(Image, "Resampling", Image).BILINEAR
    image = image.resize((IMAGE_SIZE, IMAGE_SIZE), resample=bilinear)
    x = np.asarray(image, dtype=np.float32) / np.float32(255.0)
    x = np.transpose(x, (2, 0, 1)).copy()

    x = np.maximum(_conv2d_same(x, weights["conv1.weight"], weights["conv1.bias"]), 0.0)
    # MaxPool2d(kernel_size=4, stride=4), non-overlapping.
    channels, height, width = x.shape
    if height % 4 or width % 4:
        raise ValueError("Pooling expects dimensions divisible by four")
    x = x.reshape(channels, height // 4, 4, width // 4, 4).max(axis=(2, 4))
    x = np.maximum(_conv2d_same(x, weights["conv2.weight"], weights["conv2.bias"]), 0.0)
    x = np.mean(x, axis=(1, 2), dtype=np.float32)  # AdaptiveAvgPool2d((1, 1))
    x = np.maximum(weights["fc1.weight"] @ x + weights["fc1.bias"], 0.0)
    logit = float((weights["fc2.weight"] @ x + weights["fc2.bias"])[0])
    if logit >= 0:
        return float(1.0 / (1.0 + np.exp(-logit)))
    exp_value = float(np.exp(logit))
    return exp_value / (1.0 + exp_value)


def _triangle(x, left, peak, right):
    if x <= left or x >= right:
        return 0.0
    if x <= peak:
        return float((x - left) / (peak - left))
    return float((right - x) / (right - peak))


def fuzzy_classification(haze_score):
    x = float(np.clip(haze_score, 0.0, 1.0))
    if x <= 0.3:
        clear = 1.0
    elif x < 0.5:
        clear = (0.5 - x) / 0.2
    else:
        clear = 0.0
    uncertain = _triangle(x, 0.2, 0.5, 0.8)
    if x <= 0.5:
        hazy = 0.0
    elif x < 0.7:
        hazy = (x - 0.5) / 0.2
    else:
        hazy = 1.0
    memberships = {"clear": float(clear), "uncertain": float(uncertain), "hazy": float(hazy)}
    return max(memberships, key=memberships.get).upper(), memberships


def classify_image(image_path, weights):
    score = predict_haze_score(image_path, weights)
    label, memberships = fuzzy_classification(score)
    return {"classification": label, "haze_score": score, "memberships": memberships}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("--weights", type=Path, default=DEFAULT_WEIGHTS)
    args = parser.parse_args()
    model = load_model(args.weights)
    print(classify_image(args.image, model))


if __name__ == "__main__":
    main()
