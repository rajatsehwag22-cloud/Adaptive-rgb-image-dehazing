# PYNQ-Z2 single-image E5.1 demo

The laptop page provides two independent ways to supply an image: capture one photo with the laptop camera, or choose an existing image file from the laptop. In either case, the image is sent to the PYNQ-Z2, processed by the existing E5.1 runner with the PL overlay, and the dehazed PNG is returned to the page. Both paths deliberately bypass the optional CNN classifier.

This is a still-image demonstration, not real-time video. The board service processes one image at a time, limits uploads to 8 MB, and resizes inputs whose maximum dimension exceeds 800 pixels. The existing E5.1 pipeline still performs several operations on the PS.

## Board setup

Copy this `expo_demo` folder into the deployed package so that it is at:

`/home/xilinx/jupyter_notebooks/e51_pynq_deploy/expo_demo/`

The board also needs the existing `run_e51.py`, `dehazing/`, and matching `overlay/pynq_system.bit` and `.hwh` files in `e51_pynq_deploy/`.

Generate one random token on the laptop, then use that same value on both laptop and board. Keep it private and run this service only on the expo network.

In a PYNQ terminal, start the service using the board's PYNQ Python environment. For the board's usual static address, the laptop should be able to reach port 8765 at `192.168.2.99`.

```bash
sudo env EXPO_TOKEN='PASTE_THE_SAME_RANDOM_TOKEN_HERE' \
  HOME=/home/xilinx \
  PYNQ_JUPYTER_NOTEBOOKS=/home/xilinx/jupyter_notebooks \
  PYNQ_PYTHON=python3.8 XILINX_XRT=/usr \
  PATH=/usr/local/share/pynq-venv/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin \
  /usr/local/share/pynq-venv/bin/python3 \
  /home/xilinx/jupyter_notebooks/e51_pynq_deploy/expo_demo/board_service.py \
  --host 0.0.0.0 --port 8765
```

Leave this terminal running during the demo. Stop it with Ctrl+C afterward.

## Laptop setup

The laptop server uses only Python's standard library; the camera is accessed by the browser. In PowerShell, set the same token and board address, then run `laptop_server.py`:

```powershell
$env:EXPO_TOKEN = "PASTE_THE_SAME_RANDOM_TOKEN_HERE"
$env:PYNQ_URL = "http://192.168.2.99:8765"
python .\laptop_server.py
```

Open `http://127.0.0.1:8770` in Edge.

- **Camera option:** allow camera access, frame a scene, and press **Capture photo and dehaze**. The browser scales the captured still to at most 640 x 480 before sending it.
- **Image-file option:** under **Select an image file**, choose a local JPG, PNG, or other supported image file and press **Dehaze selected image**. The page previews the selected image, displays the board result, and provides a download link.

In both options, the input and returned dehazed image appear side by side. Keep both the board service terminal and laptop server terminal open while using the page.

For a direct laptop-to-board Ethernet cable, make sure the laptop Ethernet interface and board are on the same subnet. If the board's IP address differs, update `PYNQ_URL`.

## Failure checks

- `GET http://192.168.2.99:8765/health` should return `{"status":"ready"}`.
- If processing fails, check the board terminal for the E5.1 runner error and confirm the bitstream has its matching `.hwh` beside it.
- The board service serializes requests and launches one fresh E5.1 process per photo, which releases PL DMA buffers after each request.
- This service has no general file browser or shell endpoint; the shared token is still required for image submission.
