#!/usr/bin/env python3
"""Temporary, token-protected single-image E5.1 service for the expo demo."""

import argparse
import hmac
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import cv2
import numpy as np


DEPLOY_DIR = Path(__file__).resolve().parents[1]
RUNNER = DEPLOY_DIR / "run_e51.py"
BITFILE = DEPLOY_DIR / "overlay" / "pynq_system.bit"
MAX_UPLOAD_BYTES = 8 * 1024 * 1024
MAX_PIXELS = 800 * 800
RUN_LOCK = threading.Lock()


def make_handler(token):
    class Handler(BaseHTTPRequestHandler):
        server_version = "E51Expo/1.0"

        def _send(self, status, content_type, payload, extra_headers=None):
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(payload)))
            self.send_header("Cache-Control", "no-store")
            for key, value in (extra_headers or {}).items():
                self.send_header(key, str(value))
            self.end_headers()
            self.wfile.write(payload)

        def _json_error(self, status, message):
            payload = json.dumps({"error": message}).encode("utf-8")
            self._send(status, "application/json; charset=utf-8", payload)

        def do_GET(self):
            if self.path == "/health":
                self._send(200, "application/json", b'{"status":"ready"}')
            else:
                self._json_error(404, "Not found")

        def do_POST(self):
            if self.path != "/dehaze":
                self._json_error(404, "Not found")
                return
            supplied = self.headers.get("Authorization", "")
            expected = "Bearer " + token
            if not hmac.compare_digest(supplied, expected):
                self._json_error(401, "Invalid demo token")
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
            except ValueError:
                length = 0
            if length <= 0 or length > MAX_UPLOAD_BYTES:
                self._json_error(413, "Image upload must be between 1 byte and 8 MB")
                return
            encoded = self.rfile.read(length)
            image = cv2.imdecode(np.frombuffer(encoded, dtype=np.uint8), cv2.IMREAD_COLOR)
            if image is None:
                self._json_error(400, "Could not decode uploaded image")
                return
            height, width = image.shape[:2]
            if width * height > MAX_PIXELS:
                scale = min(1.0, 800.0 / max(width, height))
                image = cv2.resize(
                    image,
                    (max(1, int(round(width * scale))), max(1, int(round(height * scale)))),
                    interpolation=cv2.INTER_AREA,
                )
            ok, jpg = cv2.imencode(".jpg", image, [cv2.IMWRITE_JPEG_QUALITY, 92])
            if not ok:
                self._json_error(500, "Could not prepare image for the E5.1 runner")
                return

            with RUN_LOCK:
                start = time.monotonic()
                try:
                    with tempfile.TemporaryDirectory(prefix="e51_expo_") as temp:
                        temp_dir = Path(temp)
                        source = temp_dir / "expo_capture.jpg"
                        output_dir = temp_dir / "results"
                        source.write_bytes(jpg.tobytes())
                        command = [
                            sys.executable, str(RUNNER),
                            "--input", str(source),
                            "--output", str(output_dir),
                            "--method", "e5.1",
                            "--overlay", str(BITFILE),
                        ]
                        run = subprocess.run(
                            command, cwd=str(DEPLOY_DIR), capture_output=True,
                            text=True, timeout=240,
                        )
                        if run.returncode != 0:
                            message = (run.stderr or run.stdout or "E5.1 runner failed")[-3000:]
                            self._json_error(500, message)
                            return
                        result = output_dir / "expo_capture_dehazed.png"
                        if not result.is_file():
                            self._json_error(500, "E5.1 runner finished without an output image")
                            return
                        output = result.read_bytes()
                except subprocess.TimeoutExpired:
                    self._json_error(504, "E5.1 processing timed out")
                    return
                except Exception as exc:
                    self._json_error(500, str(exc))
                    return

            elapsed_ms = int((time.monotonic() - start) * 1000)
            self._send(
                200,
                "image/png",
                output,
                {"X-Board-Processing-Ms": elapsed_ms},
            )

        def log_message(self, fmt, *args):
            print("[expo] " + fmt % args, flush=True)

    return Handler


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="0.0.0.0", help="Board interface to listen on")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument(
        "--token", default=os.environ.get("EXPO_TOKEN"),
        help="Shared bearer token (or set EXPO_TOKEN in the environment)",
    )
    args = parser.parse_args()
    if not args.token or len(args.token) < 16:
        parser.error("Provide a random EXPO_TOKEN of at least 16 characters")
    if not RUNNER.is_file() or not BITFILE.is_file() or not BITFILE.with_suffix(".hwh").is_file():
        parser.error("run_e51.py and the matching .bit/.hwh overlay files must be present")
    server = ThreadingHTTPServer((args.host, args.port), make_handler(args.token))
    print("E5.1 expo service listening at http://{}:{}/dehaze".format(args.host, args.port), flush=True)
    print("Press Ctrl+C to stop the temporary service.", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
