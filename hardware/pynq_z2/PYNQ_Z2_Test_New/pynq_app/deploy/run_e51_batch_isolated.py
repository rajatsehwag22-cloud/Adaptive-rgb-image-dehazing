"""Run a directory of images one fresh E5.1 process at a time.

Fresh processes release PYNQ DMA buffers between images, avoiding the CMA
allocation failures seen on long batches with changing frame dimensions.
"""

import argparse
from pathlib import Path
import subprocess
import sys


EXTENSIONS = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff", ".webp"}


def main():
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="Folder of input images")
    parser.add_argument("--output", required=True, type=Path, help="Output folder for dehazed images")
    parser.add_argument("--method", choices=("paper-baseline", "e3e", "e5.1"), default="e5.1")
    parser.add_argument("--overlay", type=Path, default=here / "overlay" / "pynq_system.bit")
    parser.add_argument("--python", default=sys.executable, help="Python executable to use")
    parser.add_argument("--debug", action="store_true", help="Also save E3-E reference and E5.1 alpha map")
    args = parser.parse_args()
    if not args.input.is_dir():
        raise SystemExit("Input folder does not exist: {}".format(args.input))
    images = sorted(p for p in args.input.rglob("*") if p.is_file() and p.suffix.lower() in EXTENSIONS)
    if not images:
        raise SystemExit("No supported images found in {}".format(args.input))
    args.output.mkdir(parents=True, exist_ok=True)

    runner = here / "run_e51.py"
    failures = []
    for index, image in enumerate(images, 1):
        relative_parent = image.relative_to(args.input).parent
        image_output = args.output / relative_parent
        command = [args.python, str(runner), "--input", str(image), "--output", str(image_output),
                   "--overlay", str(args.overlay), "--method", args.method]
        if args.debug:
            command.append("--debug")
        print("[{}/{}] {}".format(index, len(images), image.name), flush=True)
        try:
            subprocess.run(command, check=True)
        except subprocess.CalledProcessError as exc:
            failures.append((image.name, exc.returncode))
            print("FAILED: {} (exit {})".format(image.name, exc.returncode), flush=True)

    if failures:
        print("Completed with {} failure(s): {}".format(len(failures), failures))
        raise SystemExit(1)
    print("Completed all {} image(s). Results: {}".format(len(images), args.output))


if __name__ == "__main__":
    main()
