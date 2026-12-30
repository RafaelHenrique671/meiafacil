import base64
import json
import os
import socket
import struct
import subprocess
import time
import urllib.request
import cv2
import numpy as np
from PIL import Image

OUT_DIR = "artifacts/file_generation/ttl=63d/intermediate/motion_ad"
FINAL_DIR = "artifacts/file_generation/ttl=63d/output"
os.makedirs(FINAL_DIR, exist_ok=True)

SCENE_PATH = os.path.abspath(os.path.join(OUT_DIR, "scene.html"))
AUDIO_PATH = os.path.abspath(os.path.join(OUT_DIR, "audio_master.wav"))
MP4_OUT = os.path.abspath(os.path.join(FINAL_DIR, "meiafacil_ad_motion_9x16.mp4"))
PREVIEW_4X4 = os.path.abspath(os.path.join(FINAL_DIR, "meiafacil_preview_4x4.png"))
TRANSITIONS_STRIP = os.path.abspath(os.path.join(FINAL_DIR, "meiafacil_transitions.png"))

FPS = 30
DUR = 29.0
TOTAL_FRAMES = int(FPS * DUR)  # 870 frames
PORT = 9234

# Minimal RFC6455 WebSocket client (zero external dependency)
class SimpleWS:
    def __init__(self, url):
        assert url.startswith("ws://")
        rest = url[5:]
        host_port, path = rest.split("/", 1)
        host, port = host_port.split(":")
        self.sock = socket.create_connection((host, int(port)), timeout=30)
        key = base64.b64encode(os.urandom(16)).decode()
        req = (
            f"GET /{path} HTTP/1.1\r\n"
            f"Host: {host}:{port}\r\n"
            f"Upgrade: websocket\r\n"
            f"Connection: Upgrade\r\n"
            f"Sec-WebSocket-Key: {key}\r\n"
            f"Sec-WebSocket-Version: 13\r\n\r\n"
        )
        self.sock.sendall(req.encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            buf += self.sock.recv(4096)
        self.buf = buf.split(b"\r\n\r\n", 1)[1]
        self.mid = 0

    def _recv_exact(self, n):
        while len(self.buf) < n:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise EOFError("WS closed")
            self.buf += chunk
        out = self.buf[:n]
        self.buf = self.buf[n:]
        return out

    def send_text(self, text):
        data = text.encode("utf-8")
        mask = os.urandom(4)
        header = bytearray([0x81])
        L = len(data)
        if L < 126:
            header.append(0x80 | L)
        elif L < 65536:
            header.append(0x80 | 126)
            header += struct.pack("!H", L)
        else:
            header.append(0x80 | 127)
            header += struct.pack("!Q", L)
        header += mask
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(data))
        self.sock.sendall(bytes(header) + masked)

    def recv_text(self):
        chunks = []
        while True:
            b1, b2 = self._recv_exact(2)
            fin = (b1 & 0x80) != 0
            opcode = b1 & 0x0F
            length = b2 & 0x7F
            if length == 126:
                length = struct.unpack("!H", self._recv_exact(2))[0]
            elif length == 127:
                length = struct.unpack("!Q", self._recv_exact(8))[0]
            payload = self._recv_exact(length)
            if opcode == 0x8:
                raise EOFError("WS close")
            if opcode in (0x1, 0x0):
                chunks.append(payload)
                if fin:
                    return b"".join(chunks).decode("utf-8")

    def call(self, method, params=None):
        self.mid += 1
        cid = self.mid
        self.send_text(json.dumps({"id": cid, "method": method, "params": params or {}}))
        while True:
            msg = json.loads(self.recv_text())
            if msg.get("id") == cid:
                if "error" in msg:
                    raise RuntimeError(f"CDP error {method}: {msg['error']}")
                return msg.get("result", {})

    def close(self):
        try:
            self.sock.close()
        except Exception:
            pass

# Launch headless Chromium with CDP
chrome_cmd = [
    "chromium", "--headless=new", "--no-sandbox", "--disable-gpu",
    "--disable-dev-shm-usage", "--hide-scrollbars",
    "--disable-features=CDPScreenshotNewSurface",
    f"--remote-debugging-port={PORT}",
    "--window-size=1080,1920",
    "about:blank"
]
chrome = subprocess.Popen(chrome_cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

try:
    ws_url = None
    for _ in range(40):
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{PORT}/json", timeout=2) as r:
                tabs = json.loads(r.read().decode())
                for tab in tabs:
                    if tab.get("type") == "page" and "webSocketDebuggerUrl" in tab:
                        ws_url = tab["webSocketDebuggerUrl"]
                        break
                if ws_url:
                    break
        except Exception:
            time.sleep(0.25)
    if not ws_url:
        raise RuntimeError("Could not connect to Chromium CDP")

    ws = SimpleWS(ws_url)
    ws.call("Page.enable")
    ws.call("Emulation.setDeviceMetricsOverride", {
        "width": 1080, "height": 1920, "deviceScaleFactor": 1, "mobile": False
    })
    ws.call("Page.navigate", {"url": f"file://{SCENE_PATH}"})
    time.sleep(1.2)
    ws.call("Runtime.evaluate", {"expression": "document.fonts.ready", "awaitPromise": True})

    # Start FFmpeg pipe for Phase 4 spec encoding
    ffmpeg_cmd = [
        "ffmpeg", "-y",
        "-f", "image2pipe", "-vcodec", "mjpeg", "-r", str(FPS), "-i", "-",
        "-i", AUDIO_PATH,
        "-c:v", "libx264", "-profile:v", "high", "-crf", "20",
        "-maxrate", "10M", "-bufsize", "20M", "-g", "60", "-keyint_min", "60",
        "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-shortest", "-movflags", "+faststart",
        MP4_OUT
    ]
    ff = subprocess.Popen(ffmpeg_cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

    # Keyframes to capture for preview_4x4 and transitions strip
    preview_times = [0.5, 1.8, 3.8, 6.2, 8.2, 9.8, 11.4, 12.6, 13.8, 15.2, 17.5, 19.3, 21.0, 23.2, 25.8, 28.0]
    preview_frames = {int(round(t * FPS)): None for t in preview_times}
    trans_times = [3.15, 9.02, 14.37, 20.14, 24.82]
    trans_frames = {int(round(t * FPS)): None for t in trans_times}

    prev_gray = None
    mads = []

    t0 = time.time()
    for i in range(TOTAL_FRAMES):
        t_sec = i / FPS
        ws.call("Runtime.evaluate", {"expression": f"window.renderAt({t_sec:.4f})"})
        res = ws.call("Page.captureScreenshot", {"format": "jpeg", "quality": 92})
        jpg = base64.b64decode(res["data"])
        ff.stdin.write(jpg)

        # Compute OpenCV MAD for motion energy QA (sample every 2 frames for speed + all hook/trans)
        if i < 50 or i % 2 == 0 or i in trans_frames:
            arr = cv2.imdecode(np.frombuffer(jpg, np.uint8), cv2.IMREAD_GRAYSCALE)
            small = cv2.resize(arr, (180, 320))
            if prev_gray is not None:
                mads.append((t_sec, float(np.mean(np.abs(small.astype(np.float32) - prev_gray.astype(np.float32))))))
            prev_gray = small

        if i in preview_frames:
            preview_frames[i] = jpg
        if i in trans_frames:
            trans_frames[i] = jpg

    ff.stdin.close()
    _, ff_err = ff.communicate()
    if ff.returncode != 0:
        raise RuntimeError(f"FFmpeg encode failed:\n{ff_err.decode()}")
    ws.close()
    print(f"Rendered {TOTAL_FRAMES} frames in {time.time()-t0:.1f}s -> {MP4_OUT}")

    # Build 4x4 contact sheet (preview_4x4.png)
    tile_w, tile_h = 270, 480
    sheet = Image.new("RGB", (tile_w * 4, tile_h * 4), (11, 15, 23))
    for idx, t in enumerate(preview_times):
        f_idx = int(round(t * FPS))
        img = Image.open(os.path.join(OUT_DIR, f"_tmp_{idx}.jpg")) if False else None
        im_arr = cv2.imdecode(np.frombuffer(preview_frames[f_idx], np.uint8), cv2.IMREAD_COLOR)
        im_rgb = cv2.cvtColor(im_arr, cv2.COLOR_BGR2RGB)
        pil_im = Image.fromarray(im_rgb).resize((tile_w, tile_h), Image.LANCZOS)
        sheet.paste(pil_im, ((idx % 4) * tile_w, (idx // 4) * tile_h))
    sheet.save(PREVIEW_4X4)

    # Build transitions midpoint strip (transitions.png)
    t_strip = Image.new("RGB", (tile_w * len(trans_times), tile_h), (11, 15, 23))
    for idx, t in enumerate(trans_times):
        f_idx = int(round(t * FPS))
        im_arr = cv2.imdecode(np.frombuffer(trans_frames[f_idx], np.uint8), cv2.IMREAD_COLOR)
        im_rgb = cv2.cvtColor(im_arr, cv2.COLOR_BGR2RGB)
        pil_im = Image.fromarray(im_rgb).resize((tile_w, tile_h), Image.LANCZOS)
        t_strip.paste(pil_im, (idx * tile_w, 0))
    t_strip.save(TRANSITIONS_STRIP)

    # Automated QA metrics
    hook_mads = [m for ts, m in mads if ts <= 1.5]
    all_mads = [m for _, m in mads]
    print(f"QA_MOTION: hook_mean_mad={np.mean(hook_mads):.2f}, p95_mad={np.percentile(all_mads, 95):.2f}, max_mad={np.max(all_mads):.2f}")

    # Freezedetect check (>= 1.0s)
    fz = subprocess.run(
        ["ffmpeg", "-i", MP4_OUT, "-vf", "freezedetect=n=-60dB:d=1.0", "-f", "null", "-"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
    )
    freezes = [ln for ln in fz.stderr.splitlines() if "freeze_start" in ln]
    print(f"QA_FREEZE: count={len(freezes)}")

    # ffprobe check
    pr = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration,size:stream=codec_name,width,height,r_frame_rate,sample_rate,channels", "-of", "compact", MP4_OUT],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
    )
    print("QA_FFPROBE:\n" + pr.stdout.strip())
finally:
    chrome.terminate()
    chrome.wait()
