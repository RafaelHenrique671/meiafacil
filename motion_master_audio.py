import json
import os
import re
import subprocess
import wave
import numpy as np

OUT_DIR = "artifacts/file_generation/ttl=63d/intermediate/motion_ad"
os.makedirs(OUT_DIR, exist_ok=True)

VO_IN = "user_uploaded_files/ttl=63d/tool_generated/meiafacil_vo_leda.wav"
MUS_IN = "user_uploaded_files/ttl=63d/tool_generated/sunlit_trajectory.mp4"

SR = 48000
DUR = 29.0
N = int(SR * DUR)

def run(cmd):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"CMD failed: {' '.join(cmd)}\n{p.stderr}")
    return p

# 1. Process VO with broadcast EQ + compression to 48kHz stereo WAV
vo_proc = os.path.join(OUT_DIR, "vo_proc.wav")
run([
    "ffmpeg", "-y", "-i", VO_IN,
    "-af", "highpass=f=85,equalizer=f=280:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.4:g=1.8,acompressor=threshold=-16dB:ratio=3:attack=5:release=60",
    "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", vo_proc
])

# 2. Extract upbeat groove from music starting at 16.0s with carve EQ
mus_proc = os.path.join(OUT_DIR, "mus_proc.wav")
run([
    "ffmpeg", "-y", "-ss", "16.0", "-t", str(DUR), "-i", MUS_IN,
    "-vn",
    "-af", f"equalizer=f=2200:t=q:w=1.2:g=-4.2,equalizer=f=3800:t=q:w=1.2:g=-2.8,afade=t=in:st=0:d=0.35,afade=t=out:st={DUR-1.2}:d=1.2",
    "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", mus_proc
])

def read_wav_f32(path):
    with wave.open(path, "rb") as w:
        raw = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
        return raw.reshape(-1, 2)

def write_wav_f32(path, arr):
    clipped = np.clip(arr, -0.99, 0.99)
    pcm = (clipped * 32767.0).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())

vo_raw = read_wav_f32(vo_proc)
mus_raw = read_wav_f32(mus_proc)

vo = np.zeros((N, 2), dtype=np.float32)
vo[:min(len(vo_raw), N)] = vo_raw[:N]

mus = np.zeros((N, 2), dtype=np.float32)
mus[:min(len(mus_raw), N)] = mus_raw[:N]

# 3. Lookahead RMS sidechain ducking (~9 dB duck when VO active)
vo_mono = np.mean(np.abs(vo), axis=1)
win = int(SR * 0.08)
env = np.convolve(vo_mono, np.ones(win) / win, mode="same")
# Lookahead shift 30ms
shift = int(SR * 0.03)
env_la = np.zeros_like(env)
env_la[:-shift] = env[shift:]
duck_amount = np.clip(env_la / 0.04, 0.0, 1.0)
# Duck from 0.42 base down to ~0.15 (-9 dB)
gain_mus = 0.40 * (1.0 - 0.64 * duck_amount)
mus_ducked = mus * gain_mus[:, None]

# 4. Synthesize deterministic SFX cues (whoosh, pop, thud, flip_tick, riser, 3-note chime)
rng = np.random.default_rng(42)
sfx = np.zeros((N, 2), dtype=np.float32)

def add_sfx(t_sec, sig, gain=0.35, pan=0.0):
    i0 = int(t_sec * SR)
    i1 = min(N, i0 + len(sig))
    if i0 < 0 or i0 >= N or i1 <= i0:
        return
    L = gain * (1.0 - max(0.0, pan))
    R = gain * (1.0 + min(0.0, pan))
    sfx[i0:i1, 0] += sig[:i1 - i0] * L
    sfx[i0:i1, 1] += sig[:i1 - i0] * R

def make_whoosh(dur=0.42):
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    noise = rng.standard_normal(len(t)).astype(np.float32)
    # Simple moving-average lowpass sweep
    env_w = np.sin(np.pi * t / dur) ** 1.6
    tone = np.sin(2 * np.pi * (160 + 520 * (t / dur)) * t) * 0.35
    smooth = np.convolve(noise, np.ones(18) / 18, mode="same")
    return (smooth * 0.65 + tone) * env_w

def make_pop(freq=540, dur=0.11):
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    f = freq * np.exp(-t * 14.0)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 28.0)).astype(np.float32)

def make_thud(dur=0.22):
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    f = 135 * np.exp(-t * 12.0) + 45
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 14.0)).astype(np.float32)

def make_riser(dur=0.55):
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    f = 220 * (2.6 ** (t / dur))
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / dur) ** 1.5 * 0.6).astype(np.float32)

def make_chime_note(freq, dur=0.75):
    t = np.linspace(0, dur, int(SR * dur), endpoint=False)
    sig = (np.sin(2 * np.pi * freq * t) + 0.3 * np.sin(2 * np.pi * freq * 2 * t)) * np.exp(-t * 4.5)
    sig *= np.minimum(1.0, t / 0.012)
    return sig.astype(np.float32)

# Hook impact + micro-beats + 5 overlapping transitions + end chime
add_sfx(0.05, make_thud(), 0.45)
add_sfx(0.12, make_pop(680), 0.28)
add_sfx(1.50, make_pop(580), 0.22, -0.2)

# T1 (3.15s) Diagonal Whip-Pan
add_sfx(2.93, make_whoosh(0.44), 0.36, -0.3)
add_sfx(3.18, make_thud(), 0.38)
# Micro-beat 2b (5.60s)
add_sfx(5.58, make_pop(620), 0.26, 0.2)

# T2 (9.02s) Venetian Split
add_sfx(8.80, make_whoosh(0.44), 0.34, 0.3)
add_sfx(9.05, make_pop(700), 0.28)
# 3D Card Flip tick (11.6s)
add_sfx(11.60, make_pop(840, 0.08), 0.24)

# T3 (14.37s) Card Portal + Iris Reveal
add_sfx(14.15, make_whoosh(0.44), 0.35)
add_sfx(14.40, make_thud(), 0.35)
# App UI ticks
add_sfx(16.20, make_pop(640), 0.22, -0.2)
add_sfx(17.90, make_pop(760), 0.22, 0.2)

# T4 (20.14s) Split Curtain Doors
add_sfx(19.92, make_whoosh(0.44), 0.36)
add_sfx(20.16, make_thud(), 0.42)
# Price anchor pop (22.54s)
add_sfx(22.52, make_pop(880), 0.32)

# T5 (24.82s) Color-Inversion Circle + Riser -> End-Card
add_sfx(24.30, make_riser(0.55), 0.28)
add_sfx(24.82, make_thud(), 0.45)

# 3-note brand chime (C5 - E5 - G5) at end-card
add_sfx(27.35, make_chime_note(523.25), 0.24, -0.2)
add_sfx(27.52, make_chime_note(659.25), 0.24, 0.0)
add_sfx(27.69, make_chime_note(783.99, 1.1), 0.28, 0.2)

# Mix all layers
mix = vo * 1.15 + mus_ducked + sfx * 0.85
raw_mix_path = os.path.join(OUT_DIR, "mix_raw.wav")
write_wav_f32(raw_mix_path, mix)

# 5. 2-pass FFmpeg loudnorm (-14 LUFS, -1.7 dBTP, LRA 9)
p1 = run([
    "ffmpeg", "-y", "-i", raw_mix_path,
    "-af", "loudnorm=I=-14:TP=-1.7:LRA=9:print_format=json",
    "-f", "null", "-"
])
m = re.search(r"\{[\s\S]*\}", p1.stderr)
stats = json.loads(m.group(0))
print("PASS1:", stats["input_i"], "LUFS, TP:", stats["input_tp"])

master_wav = os.path.join(OUT_DIR, "audio_master.wav")
p2 = run([
    "ffmpeg", "-y", "-i", raw_mix_path,
    "-af", (
        f"loudnorm=I=-14:TP=-1.7:LRA=9:linear=true:"
        f"measured_I={stats['input_i']}:measured_LRA={stats['input_lra']}:"
        f"measured_TP={stats['input_tp']}:measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}:print_format=json"
    ),
    "-ar", str(SR), "-ac", "2", "-c:a", "pcm_s16le", master_wav
])
m2 = re.search(r"\{[\s\S]*\}", p2.stderr)
stats2 = json.loads(m2.group(0))
print("MASTER FINAL:", stats2["output_i"], "LUFS, TP:", stats2["output_tp"], "dBTP, LRA:", stats2["output_lra"])
