#!/usr/bin/env python3
"""Transcribe a video's audio with faster-whisper base, word-level timestamps.
Usage: transcribe.py <video.mp4> <out_prefix>
Writes <out_prefix>.json (segments + words) and <out_prefix>.srt (raw segments).
Run with the venv that has faster-whisper (e.g. ~/.local/video-tools-venv/bin/python).
If the model download stalls, set HF_HUB_DISABLE_XET=1 (and HF_HUB_OFFLINE=1
once the model is cached).
Workaround: extract audio to 16kHz mono wav, load via wave module into a
float32 numpy array, pass the array to model.transcribe (file paths fail)."""
import json, subprocess, sys, wave
import numpy as np
from faster_whisper import WhisperModel

video, prefix = sys.argv[1], sys.argv[2]
wav = prefix + ".16k.wav"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video,
                "-vn", "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", wav],
               check=True)
with wave.open(wav, "rb") as w:
    n = w.getnframes()
    audio = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768.0
print(f"audio {len(audio)/16000:.1f}s", flush=True)
model = WhisperModel("base", device="cpu", compute_type="int8")
segments, info = model.transcribe(audio, language="zh", word_timestamps=True)
segs = []
for s in segments:
    segs.append({
        "start": round(s.start, 3), "end": round(s.end, 3), "text": s.text.strip(),
        "words": [{"start": round(w.start, 3), "end": round(w.end, 3), "word": w.word}
                  for w in (s.words or [])],
    })
    print(f"[{s.start:7.2f} --> {s.end:7.2f}] {s.text.strip()}", flush=True)
json.dump({"segments": segs}, open(prefix + ".json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)

def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")
with open(prefix + ".srt", "w", encoding="utf-8") as f:
    for i, s in enumerate(segs, 1):
        f.write(f"{i}\n{ts(s['start'])} --> {ts(s['end'])}\n{s['text']}\n\n")
print(f"wrote {len(segs)} segments", flush=True)
