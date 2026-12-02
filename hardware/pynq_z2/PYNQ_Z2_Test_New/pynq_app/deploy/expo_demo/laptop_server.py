#!/usr/bin/env python3
"""Serve camera and file-upload dehazing options, relaying still images to PYNQ."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


PAGE = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>E5.1 Image Dehazing</title>
<style>
:root{font-family:Segoe UI,Arial,sans-serif;color:#172033;background:#f3f6fb}body{margin:0;padding:30px;max-width:1100px;margin-inline:auto}
h1{margin:0 0 8px;font-size:30px}.sub{color:#53627a;margin:0 0 22px}.panel{background:white;border:1px solid #dce3ee;border-radius:14px;padding:20px;box-shadow:0 6px 24px #1d365012}
.controls{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:16px}button{border:0;border-radius:9px;padding:12px 18px;font-size:15px;font-weight:600;cursor:pointer;background:#165dca;color:white}button.secondary{background:#e7eef8;color:#19375f}button:disabled{opacity:.48;cursor:default}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px}.frame{border:1px solid #dce3ee;border-radius:10px;padding:12px;min-width:0}h2{font-size:17px;margin:0 0 10px}video,img{width:100%;max-height:460px;object-fit:contain;background:#111;border-radius:7px;min-height:230px}.result-empty{display:grid;place-items:center;height:260px;background:#f4f6f9;color:#758198;border-radius:7px;text-align:center;padding:12px;box-sizing:border-box}.status{margin-top:16px;padding:12px 14px;background:#f4f6f9;border-radius:8px;color:#42516a;min-height:22px}.download{display:none;margin-top:12px;color:#1458b7;font-weight:600}.file-controls{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin:14px 0}.file-controls input{max-width:100%}small{color:#68758a;display:block;margin-top:15px}.divider{border:0;border-top:1px solid #e5eaf2;margin:26px 0}@media(max-width:700px){body{padding:16px}.grid{grid-template-columns:1fr}}
</style></head><body><h1>E5.1 Image Dehazing</h1><p class="sub">Choose either a photo captured by the laptop camera or an image file from your computer. Each still image is sent to the PYNQ-Z2 for E5.1 processing.</p>
<section class="panel"><h2>Option 1: Capture a photo</h2><div class="controls"><button id="enable">Enable laptop camera</button><button id="capture" disabled>Capture photo and dehaze</button><button id="retake" class="secondary" disabled>Retake</button><button id="stop" class="secondary" disabled>Stop camera</button></div>
<div class="grid"><div class="frame"><h2>Camera / captured input</h2><video id="video" autoplay playsinline muted></video><img id="captured" hidden alt="Captured input photo"></div><div class="frame"><h2>E5.1 output from PYNQ-Z2</h2><div id="empty" class="result-empty">The dehazed image will appear here.</div><img id="output" hidden></div></div>
<canvas id="canvas" hidden></canvas><div id="status" class="status">Ready. Enable the camera, frame a scene, then capture it.</div><a id="download" class="download" download="e51_dehazed.png">Download dehazed photo</a>
<hr class="divider"><h2>Option 2: Select an image file</h2><p>Select a JPG, PNG, or another image format supported by the browser and OpenCV. Images over 8 MB are not accepted.</p>
<div class="file-controls"><input id="imageFile" type="file" accept="image/*"><button id="uploadProcess" disabled>Select an image first</button></div>
<div class="grid"><div class="frame"><h2>Selected image</h2><div id="fileInputEmpty" class="result-empty">Choose an image file from this computer.</div><img id="filePreview" hidden alt="Selected image preview"></div><div class="frame"><h2>Dehazed result from PYNQ-Z2</h2><div id="fileOutputEmpty" class="result-empty">The dehazed result will appear here.</div><img id="fileOutput" hidden alt="Dehazed image result"></div></div>
<div id="fileStatus" class="status">Choose an image file to begin.</div><a id="fileDownload" class="download" download="e51_dehazed_upload.png">Download dehazed image</a>
<small>Both options process one still image at a time, bypass the optional CNN classifier, and use the PYNQ-Z2 E5.1 pipeline. Continuous live video is not implemented.</small></section>
<script>
const video=document.getElementById('video'), canvas=document.getElementById('canvas'), statusEl=document.getElementById('status');
const enable=document.getElementById('enable'), capture=document.getElementById('capture'), retake=document.getElementById('retake'), stop=document.getElementById('stop');
const output=document.getElementById('output'), captured=document.getElementById('captured'), empty=document.getElementById('empty'), download=document.getElementById('download');
let stream=null, resultUrl=null;
enable.onclick=async()=>{try{stream=await navigator.mediaDevices.getUserMedia({video:{width:{ideal:640},height:{ideal:480}},audio:false});video.srcObject=stream;await video.play();capture.disabled=false;stop.disabled=false;enable.disabled=true;statusEl.textContent='Camera ready. Capture a photo when the scene is framed.'}catch(e){statusEl.textContent='Camera could not start: '+e.message+' Check browser permission and camera connection.'}};
stop.onclick=()=>{if(stream)stream.getTracks().forEach(t=>t.stop());stream=null;video.pause();video.srcObject=null;video.hidden=false;captured.hidden=true;capture.disabled=true;retake.disabled=true;stop.disabled=true;enable.disabled=false;statusEl.textContent='Camera stopped.'};
retake.onclick=()=>{captured.hidden=true;video.hidden=false;video.play();capture.disabled=false;retake.disabled=true;output.hidden=true;empty.hidden=false;download.style.display='none';statusEl.textContent='Camera ready. Frame the next scene and capture it.'};
capture.onclick=()=>{if(!stream||!video.videoWidth){statusEl.textContent='Enable the camera first.';return}capture.disabled=true;statusEl.textContent='Capturing and sending the photo to the PYNQ-Z2…';const scale=Math.min(1,640/video.videoWidth,480/video.videoHeight);canvas.width=Math.max(1,Math.round(video.videoWidth*scale));canvas.height=Math.max(1,Math.round(video.videoHeight*scale));canvas.getContext('2d').drawImage(video,0,0,canvas.width,canvas.height);canvas.toBlob(async blob=>{if(!blob){statusEl.textContent='Could not capture a camera frame.';capture.disabled=false;return}if(resultUrl)URL.revokeObjectURL(resultUrl);const inputUrl=URL.createObjectURL(blob);video.pause();video.hidden=true;captured.src=inputUrl;captured.hidden=false;try{const start=performance.now();const response=await fetch('/process',{method:'POST',headers:{'Content-Type':'image/jpeg'},body:blob});if(!response.ok){const msg=await response.text();throw Error(msg||('Request failed '+response.status))}const outBlob=await response.blob();resultUrl=URL.createObjectURL(outBlob);output.src=resultUrl;output.hidden=false;empty.hidden=true;download.href=resultUrl;download.style.display='inline-block';statusEl.textContent='Done. Board processing '+response.headers.get('X-Board-Processing-Ms')+' ms; total round trip '+Math.round(performance.now()-start)+' ms.'}catch(e){statusEl.textContent='Dehazing failed: '+e.message+'. Check that the PYNQ service is running and reachable.'}finally{retake.disabled=false}},'image/jpeg',0.92)};
const imageFile=document.getElementById('imageFile'), uploadProcess=document.getElementById('uploadProcess');
const filePreview=document.getElementById('filePreview'), fileOutput=document.getElementById('fileOutput');
const fileInputEmpty=document.getElementById('fileInputEmpty'), fileOutputEmpty=document.getElementById('fileOutputEmpty');
const fileStatus=document.getElementById('fileStatus'), fileDownload=document.getElementById('fileDownload');
let selectedFile=null, previewUrl=null, fileResultUrl=null;
imageFile.onchange=()=>{selectedFile=imageFile.files&&imageFile.files[0];if(!selectedFile){uploadProcess.disabled=true;uploadProcess.textContent='Select an image first';fileStatus.textContent='Choose an image file to begin.';return}if(!selectedFile.type.startsWith('image/')){selectedFile=null;uploadProcess.disabled=true;uploadProcess.textContent='Select an image first';fileStatus.textContent='Please choose an image file.';return}if(selectedFile.size>8*1024*1024){selectedFile=null;uploadProcess.disabled=true;uploadProcess.textContent='Select an image first';fileStatus.textContent='This file is larger than 8 MB. Choose a smaller image.';return}if(previewUrl)URL.revokeObjectURL(previewUrl);previewUrl=URL.createObjectURL(selectedFile);filePreview.src=previewUrl;filePreview.hidden=false;fileInputEmpty.hidden=true;fileOutput.hidden=true;fileOutputEmpty.hidden=false;fileDownload.style.display='none';uploadProcess.disabled=false;uploadProcess.textContent='Dehaze selected image';fileStatus.textContent='Selected '+selectedFile.name+' ('+(selectedFile.size/1024/1024).toFixed(2)+' MB).';};
uploadProcess.onclick=async()=>{if(!selectedFile)return;uploadProcess.disabled=true;fileStatus.textContent='Uploading image to the PYNQ-Z2 and running E5.1…';if(fileResultUrl)URL.revokeObjectURL(fileResultUrl);try{const start=performance.now();const response=await fetch('/process',{method:'POST',headers:{'Content-Type':selectedFile.type||'application/octet-stream'},body:selectedFile});if(!response.ok){const msg=await response.text();throw Error(msg||('Request failed '+response.status))}const result=await response.blob();fileResultUrl=URL.createObjectURL(result);fileOutput.src=fileResultUrl;fileOutput.hidden=false;fileOutputEmpty.hidden=true;fileDownload.href=fileResultUrl;fileDownload.download='e51_'+selectedFile.name.replace(/\.[^.]+$/,'')+'_dehazed.png';fileDownload.style.display='inline-block';fileStatus.textContent='Done. Board processing '+response.headers.get('X-Board-Processing-Ms')+' ms; total round trip '+Math.round(performance.now()-start)+' ms.'}catch(e){fileStatus.textContent='Dehazing failed: '+e.message+'. Check the board service and shared token.'}finally{uploadProcess.disabled=false}};
</script></body></html>'''


BOARD_URL = os.environ.get("PYNQ_URL", "http://192.168.2.99:8765").rstrip("/")
TOKEN = os.environ.get("EXPO_TOKEN", "")
MAX_UPLOAD_BYTES = 8 * 1024 * 1024


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in ("/", "/index.html"):
            self.send_error(404)
            return
        payload = PAGE.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(payload)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(payload)

    def do_POST(self):
        if self.path != "/process":
            self.send_error(404)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = 0
        if length <= 0 or length > MAX_UPLOAD_BYTES:
            self.send_error(413, "Image upload must be between 1 byte and 8 MB")
            return
        image_bytes = self.rfile.read(length)
        req = Request(
            BOARD_URL + "/dehaze",
            data=image_bytes,
            headers={"Content-Type": "image/jpeg", "Authorization": "Bearer " + TOKEN},
            method="POST",
        )
        try:
            with urlopen(req, timeout=270) as response:
                result = response.read()
                self.send_response(200)
                self.send_header("Content-Type", response.headers.get("Content-Type", "image/png"))
                self.send_header("Content-Length", str(len(result)))
                self.send_header("Cache-Control", "no-store")
                self.send_header("X-Board-Processing-Ms", response.headers.get("X-Board-Processing-Ms", ""))
                self.end_headers()
                self.wfile.write(result)
        except HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")
            self.send_error(502, detail[:1200])
        except (URLError, TimeoutError) as exc:
            self.send_error(502, "Could not reach PYNQ board: {}".format(exc))

    def log_message(self, fmt, *args):
        print("[laptop] " + fmt % args, flush=True)


def main():
    if len(TOKEN) < 16:
        raise SystemExit("Set EXPO_TOKEN to the same random token used by board_service.py")
    port = int(os.environ.get("EXPO_PORT", "8770"))
    server = HTTPServer(("127.0.0.1", port), Handler)
    print("Expo demo page: http://127.0.0.1:{}".format(port), flush=True)
    print("PYNQ service: {}".format(BOARD_URL), flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
