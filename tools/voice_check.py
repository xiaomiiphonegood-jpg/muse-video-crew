#!/usr/bin/env python3
"""Voice check: median F0 per subtitle cue, to spot voice swaps.

Generalised from the Magic Academy EP01 pitch check (2026-11-30).
Reads speakers from a JSON list aligned with the SRT cue order
(e.g. ["沈青", "顾迟", "沈青", ...]), so nothing is hardcoded to
one project. Baselines are auto-calibrated from the cues themselves:
each speaker's baseline is the median of that speaker's cue medians.
A cue is flagged when its median F0 is closer to another speaker's
baseline than to its own.

Reliable only in calm passages: in shouted/action passages music and
shouting push everyone to 400-500 Hz and the numbers stop meaning
anything. A flagged cue is a reason to listen, not proof of a swap.
No voiced frames means "could not measure", not "passed".

Usage:
  python3 voice_check.py <audio-16k.wav> <cues.srt> --speakers speakers.json
  (run with the venv that has librosa, e.g. ~/.local/video-tools-venv/bin/python)
"""
import argparse
import json
import re
import sys

import numpy as np
import librosa


def ts(s):
    h, m, rest = s.split(":")
    return int(h) * 3600 + int(m) * 60 + float(rest.replace(",", "."))


def read_cues(path):
    cues, cur = [], {}
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if "-->" in line:
            a, b = line.split("-->")
            cur = {"start": ts(a.strip()), "end": ts(b.strip())}
        elif line and cur and "text" not in cur:
            cur["text"] = line
            cues.append(cur)
            cur = {}
    return cues


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("audio", help="16kHz mono wav (extract with ffmpeg first)")
    p.add_argument("srt", help="corrected SRT, one cue per line of dialogue")
    p.add_argument("--speakers", required=True,
                   help="JSON list of speaker names, one per cue, in SRT order")
    p.add_argument("--fmin", type=float, default=75)
    p.add_argument("--fmax", type=float, default=500)
    p.add_argument("--flag-gap", type=float, default=40.0,
                   help="flag a cue when it sits this many Hz closer to "
                        "another speaker's baseline than to its own")
    args = p.parse_args()

    speakers = json.load(open(args.speakers, encoding="utf-8"))
    cues = read_cues(args.srt)
    if len(speakers) != len(cues):
        print(f"ERROR: {len(speakers)} speakers for {len(cues)} cues; "
              "the list must line up with the SRT order.", file=sys.stderr)
        return 2

    y, sr = librosa.load(args.audio, sr=16000, mono=True)
    print(f"{len(cues)} cues", flush=True)
    res = []  # (index, speaker, median_f0, n_voiced, text)
    for i, (c, sp) in enumerate(zip(cues, speakers), 1):
        s0 = max(0, int((c["start"] + 0.05) * sr))
        s1 = int((c["end"] - 0.05) * sr)
        seg = y[s0:s1]
        if len(seg) < sr * 0.3:
            print(f"{i:2d} {sp:4s} too short", flush=True)
            continue
        f0, _, _ = librosa.pyin(seg, fmin=args.fmin, fmax=args.fmax, sr=sr)
        voiced = f0[~np.isnan(f0)] if f0 is not None else np.array([])
        if len(voiced) < 5:
            print(f"{i:2d} {sp:4s} no voiced frames  {c['text']}", flush=True)
            continue
        med = float(np.median(voiced))
        res.append((i, sp, med, len(voiced), c["text"]))
        print(f"{i:2d} {sp:4s} F0med={med:6.1f}Hz voiced={len(voiced):3d}  "
              f"{c['text']}", flush=True)

    baselines = {}
    counts = {}
    for sp in sorted({r[1] for r in res}):
        vals = [r[2] for r in res if r[1] == sp]
        baselines[sp] = float(np.median(vals))
        counts[sp] = len(vals)
        print(f"{sp}: n={len(vals)} baseline={baselines[sp]:.1f}Hz "
              f"range={min(vals):.0f}-{max(vals):.0f}", flush=True)

    flagged = 0
    for i, sp, med, _, text in res:
        if sp == "?" or len(baselines) < 2:
            continue
        own = abs(med - baselines[sp])
        # A "baseline" from 1-2 cues (a passer-by, an unidentified line)
        # is not a baseline; only compare against speakers with >= 3 cues.
        others = {o: abs(med - b) for o, b in baselines.items()
                  if o != sp and counts[o] >= 3}
        nearest, dist = min(others.items(), key=lambda kv: kv[1])
        if dist + args.flag_gap < own:
            flagged += 1
            print(f"FLAG {i:2d} script={sp} F0med={med:.1f}Hz "
                  f"closer to {nearest} ({baselines[nearest]:.1f}Hz) "
                  f"than to own baseline ({baselines[sp]:.1f}Hz)  {text}",
                  flush=True)
    print(f"{flagged} flagged cue(s) - listen to each before calling it a swap",
          flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
