import os
import subprocess
import cv2
import numpy as np
from PIL import Image

OUT_DIR = "/working_dir/c_3f6e04169d135d81/artifacts/file_generation/ttl=63d/output"
MP4_OUT = os.path.join(OUT_DIR, "meiafacil_ad_motion_9x16.mp4")
PREVIEW_4X4 = os.path.join(OUT_DIR, "meiafacil_preview_4x4.png")
TRANSITIONS_STRIP = os.path.join(OUT_DIR, "meiafacil_transitions.png")

FPS = 30
preview_times = [0.5, 1.8, 3.8, 6.2, 8.2, 9.8, 11.4, 12.6, 13.8, 15.2, 17.5, 19.3, 21.0, 23.2, 25.8, 28.0]
trans_times = [3.15, 9.02, 14.37, 20.14, 24.82]

cap = cv2.VideoCapture(MP4_OUT)
if not cap.isOpened():
    raise RuntimeError("Failed to open MP4")

total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
print(f"OPENED MP4: total_frames={total_frames}")

preview_idx = {int(round(t * FPS)): None for t in preview_times}
trans_idx = {int(round(t * FPS)): None for t in trans_times}

prev_gray = None
mads = []
i = 0
while True:
    ret, frame = cap.read()
    if not ret:
        break
    t_sec = i / FPS
    if i < 50 or i % 2 == 0 or i in trans_idx:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        small = cv2.resize(gray, (180, 320))
        if prev_gray is not None:
            mads.append((t_sec, float(np.mean(np.abs(small.astype(np.float32) - prev_gray.astype(np.float32))))))
        prev_gray = small
    if i in preview_idx:
        preview_idx[i] = frame.copy()
    if i in trans_idx:
        trans_idx[i] = frame.copy()
    i += 1
cap.release()

tile_w, tile_h = 270, 480
sheet = Image.new("RGB", (tile_w * 4, tile_h * 4), (11, 15, 23))
for idx, t in enumerate(preview_times):
    f_idx = int(round(t * FPS))
    im_rgb = cv2.cvtColor(preview_idx[f_idx], cv2.COLOR_BGR2RGB)
    pil_im = Image.fromarray(im_rgb).resize((tile_w, tile_h), Image.LANCZOS)
    sheet.paste(pil_im, ((idx % 4) * tile_w, (idx // 4) * tile_h))
sheet.save(PREVIEW_4X4)

t_strip = Image.new("RGB", (tile_w * len(trans_times), tile_h), (11, 15, 23))
for idx, t in enumerate(trans_times):
    f_idx = int(round(t * FPS))
    im_rgb = cv2.cvtColor(trans_idx[f_idx], cv2.COLOR_BGR2RGB)
    pil_im = Image.fromarray(im_rgb).resize((tile_w, tile_h), Image.LANCZOS)
    t_strip.paste(pil_im, (idx * tile_w, 0))
t_strip.save(TRANSITIONS_STRIP)

hook_mads = [m for ts, m in mads if ts <= 1.5]
all_mads = [m for _, m in mads]
print(f"QA_MOTION: hook_mean_mad={np.mean(hook_mads):.2f}, p95_mad={np.percentile(all_mads, 95):.2f}, max_mad={np.max(all_mads):.2f}")

fz = subprocess.run(
    ["ffmpeg", "-i", MP4_OUT, "-vf", "freezedetect=n=-60dB:d=1.0", "-f", "null", "-"],
    stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
)
freezes = [ln for ln in fz.stderr.splitlines() if "freeze_start" in ln]
print(f"QA_FREEZE: count={len(freezes)}")
for ln in freezes:
    print("  FREEZE:", ln)

eb = subprocess.run(
    ["ffmpeg", "-i", MP4_OUT, "-af", "ebur128=peak=true", "-f", "null", "-"],
    stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
)
for ln in eb.stderr.splitlines()[-15:]:
    if any(k in ln for k in ["I:", "LRA:", "Peak:"]):
        print("QA_AUDIO:", ln.strip())

pr = subprocess.run(
    ["ffprobe", "-v", "error", "-show_entries", "format=duration,size:stream=codec_name,width,height,r_frame_rate,sample_rate,channels", "-of", "compact", MP4_OUT],
    stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
)
print("QA_FFPROBE:\n" + pr.stdout.strip())
