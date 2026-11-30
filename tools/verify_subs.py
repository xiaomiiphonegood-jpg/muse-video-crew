#!/usr/bin/env python3
"""Verify a corrected SRT against a fresh transcription of the final film.
For each cue, check that the fresh transcript has words inside the cue
window whose characters cover the cue text.

Generalised from the Magic Academy EP01 180s v4 check (2026-11-30).
Usage: verify_subs.py <corrected.srt> <fresh-transcript.json>
The transcript JSON must have {"segments": [{"words": [{"start","end","word"}]}]}
as written by tools/transcribe.py (faster-whisper, word_timestamps=True).
"""
import argparse
import json
import re
import sys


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


def norm(t):
    return re.sub(r"[，。……！？、\s]", "", t)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("srt", help="corrected SRT to verify")
    p.add_argument("transcript", help="fresh transcript JSON (transcribe.py output)")
    p.add_argument("--tolerance", type=float, default=0.3,
                   help="seconds of slack at each end of a cue window")
    p.add_argument("--min-coverage", type=float, default=0.5,
                   help="fraction of the cue's characters that must be heard in-window")
    args = p.parse_args()

    cues = read_cues(args.srt)
    d = json.load(open(args.transcript, encoding="utf-8"))
    words = []
    for s in d["segments"]:
        words.extend(s.get("words") or [])

    bad = 0
    for i, c in enumerate(cues, 1):
        inside = [w for w in words
                  if w["start"] >= c["start"] - args.tolerance
                  and w["end"] <= c["end"] + args.tolerance]
        heard = "".join(w["word"] for w in inside)
        want, got = norm(c["text"]), norm(heard)
        cov = sum(1 for ch in want if ch in got) / max(len(want), 1)
        flag = "" if cov >= args.min_coverage and inside else "  <-- CHECK"
        if flag:
            bad += 1
        print(f"{i:2d} {c['start']:7.2f}-{c['end']:7.2f} cov={cov:.2f} "
              f"heard='{heard}' want='{c['text']}'{flag}")
    print(f"{len(cues)} cues, {bad} need checking")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
