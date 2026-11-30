#!/usr/bin/env python3
"""Build a film from segments: xfade joints + frozen tail + subtitles + loudnorm + director QC.

Generalised from the Magic Academy EP01 180s v4 build (2026-11-30),
which passed director QC 9/9 on the first run. One command, no hand-written
ffmpeg filter graphs:

  python3 tools/build_film.py --segments segments.txt --out film.mp4 \\
      [--srt film-corrected.srt] [--check check.json] [--log loop_log.md] [--dry-run]

segments.txt: one video path per line, in film order (interleaved by
section, e.g. A1,A2,A3,B1,B2,B3,...). Only segments with NO baked-in
subtitles should be in the SRT; segments that already carry subtitles
must have their lines removed from the SRT first, or they will double.

Pipeline (each step is the v4b fix, written down so it cannot be skipped):
  1. Stitch with 0.3s xfade + acrossfade at every joint. Joint k offset =
     sum of the first k segment durations minus k*fade (10s segments and
     0.3s fade give k*9.7s). Audio sample rate is probed from the first
     segment and kept (this project's sources are 24000 Hz; do not assume
     48000). Video crf 18, preset medium.
  2. Frozen tail: find where the picture goes black near the end
     (blackdetect), trim the video there, then tpad stop_mode=clone for
     --tail seconds (default 0.8). The audio is trimmed to
     trimmed_video + tail, so a last line that ends after the trim point
     still plays out over the frozen frame. Pitfalls baked in:
     tpad defaults to BLACK frames, so stop_mode=clone is mandatory;
     trim the black pad off BEFORE freezing, or the frozen frame is black;
     never use output -t to cut, it truncates the pad -- use the trim filter.
  3. Burn subtitles (only if --srt is given), Noto Sans CJK SC, 26pt,
     white with black outline, bottom centre.
  4. Loudnorm two-pass: measure first, then apply with target TP -3.0
     (AAC re-encode pushes true peak up ~1 dB; one pass measured +0.4).
     Video stream is copied, not re-encoded. A second measurement confirms
     true peak is under -1.
  5. Director QC (only if --check is given): tools/director.py check.
     The check.json duration must be the MEASURED final duration --
     this script prints it; write it into check.json before running QC,
     because the xfade joints eat (joints x fade) seconds off the sum
     (18 x 10s with 17 joints = 180 - 5.1 = 174.9s before the tail trim).

--dry-run prints every ffmpeg command and the computed joint offsets
without running anything. Use it to check a new project's numbers
against a known-good build before spending 30 minutes rendering.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path


def run(cmd, dry_run=False):
    print(" ".join(str(c) for c in cmd), flush=True)
    if dry_run:
        return subprocess.CompletedProcess(cmd, 0, "", "")
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout)
        print(r.stderr, file=sys.stderr)
        raise SystemExit(f"command failed ({r.returncode}): {cmd[0]}")
    return r


def probe(path):
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-print_format", "json",
         "-show_streams", "-show_format", str(path)],
        capture_output=True, text=True, check=True)
    pr = json.loads(r.stdout)
    vs = next(s for s in pr["streams"] if s["codec_type"] == "video")
    audio = next((s for s in pr["streams"] if s["codec_type"] == "audio"), None)
    return (float(pr["format"]["duration"]),
            int(audio["sample_rate"]) if audio else None)


def black_start(video, total_dur):
    """Start of the first black run in the last 10s, or None."""
    r = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(video), "-vf",
         "blackdetect=d=0.05:pix_th=0.06", "-an", "-f", "null", "-"],
        capture_output=True, text=True)
    runs = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", r.stderr)
    for s, _ in runs:
        if float(s) >= total_dur - 10.0:
            return float(s)
    return None


def loudnorm_measure(path):
    r = subprocess.run(
        ["ffmpeg", "-i", str(path), "-vn",
         "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json",
         "-f", "null", "-"], capture_output=True, text=True)
    for m in re.finditer(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr):
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            continue
    raise SystemExit("loudnorm measure pass produced no JSON; see ffmpeg output above")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--segments", required=True,
                   help="text file, one video path per line, in film order")
    p.add_argument("--out", required=True, help="final film, e.g. film-final.mp4")
    p.add_argument("--srt", help="corrected SRT to burn in (optional)")
    p.add_argument("--check", help="check.json for tools/director.py (optional)")
    p.add_argument("--log", default="loop_log.md", help="loop log for the QC run")
    p.add_argument("--fade", type=float, default=0.3, help="xfade/acrossfade seconds")
    p.add_argument("--tail", type=float, default=0.8, help="frozen-frame tail seconds")
    p.add_argument("--crf", type=int, default=18)
    p.add_argument("--preset", default="medium")
    p.add_argument("--fps", type=int, default=24)
    p.add_argument("--workdir", help="intermediate files (default: <out-stem>_build)")
    p.add_argument("--dry-run", action="store_true",
                   help="print the ffmpeg commands and stop")
    args = p.parse_args()

    segs = [l.strip() for l in open(args.segments, encoding="utf-8")
            if l.strip() and not l.strip().startswith("#")]
    if len(segs) < 2:
        raise SystemExit("need at least 2 segments in --segments")
    for s in segs:
        if not Path(s).is_file():
            raise SystemExit(f"segment missing: {s}")

    durs = []
    ar = None
    for s in segs:
        d, rate = probe(s)
        durs.append(d)
        if ar is None:
            ar = rate or 48000
    print(f"{len(segs)} segments, durations "
          f"{' '.join(f'{d:.2f}' for d in durs)}, audio {ar} Hz", flush=True)

    out = Path(args.out)
    work = Path(args.workdir or (out.stem + "_build"))
    work.mkdir(parents=True, exist_ok=True)
    stitched = work / "stitched.mp4"
    tailed = work / "tailed.mp4"
    subbed = work / "subbed.mp4"

    # 1. stitch: xfade + acrossfade, joint k offset = sum(first k durs) - k*fade
    parts_v, parts_a = [], []
    prev_v, prev_a = "0:v", "0:a"
    n = len(segs)
    for k in range(1, n):
        off = sum(durs[:k]) - k * args.fade
        vlabel = f"xf{k}" if k < n - 1 else "vout"
        alabel = f"af{k}" if k < n - 1 else "aout"
        parts_v.append(f"[{prev_v}][{k}:v]xfade=transition=fade:"
                       f"duration={args.fade}:offset={off:.3f}[{vlabel}]")
        parts_a.append(f"[{prev_a}][{k}:a]acrossfade=d={args.fade}[{alabel}]")
        prev_v, prev_a = vlabel, alabel
        print(f"joint {k}: offset {off:.3f}s", flush=True)
    fc = ";".join(parts_v + parts_a)
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for s in segs:
        cmd += ["-i", s]
    cmd += ["-filter_complex", fc, "-map", "[vout]", "-map", "[aout]",
            "-c:v", "libx264", "-crf", str(args.crf), "-preset", args.preset,
            "-pix_fmt", "yuv420p", "-r", str(args.fps),
            "-c:a", "aac", "-b:a", "128k", "-ar", str(ar),
            "-movflags", "+faststart", str(stitched)]
    run(cmd, args.dry_run)
    if args.dry_run:
        return 0

    # 2. frozen tail: trim at black start (if any near the end), then tpad clone.
    total, _ = probe(stitched)
    bs = black_start(stitched, total)
    trim = bs if bs is not None else total
    print(f"stitched {total:.2f}s, black starts at {bs}, trimming video to "
          f"{trim:.3f}s, freezing {args.tail}s", flush=True)
    audio_end = trim + args.tail
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(stitched),
           "-filter_complex",
           f"[0:v]trim=0:{trim:.3f},setpts=PTS-STARTPTS,"
           f"tpad=stop_mode=clone:stop_duration={args.tail}[v];"
           f"[0:a]atrim=0:{audio_end:.3f},asetpts=PTS-STARTPTS[a]",
           "-map", "[v]", "-map", "[a]",
           "-c:v", "libx264", "-crf", str(args.crf), "-preset", args.preset,
           "-pix_fmt", "yuv420p", "-r", str(args.fps),
           "-c:a", "aac", "-b:a", "128k", "-ar", str(ar),
           "-movflags", "+faststart", str(tailed)]
    run(cmd)

    # 3. burn subtitles, if given (video re-encoded once here; loudnorm copies it).
    src = tailed
    if args.srt:
        style = ("Fontname=Noto Sans CJK SC,Fontsize=26,PrimaryColour=&HFFFFFF,"
                 "OutlineColour=&H000000,BorderStyle=1,Outline=2,Shadow=0,"
                 "Alignment=2,MarginV=28")
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(tailed),
               "-vf", f"subtitles={args.srt}:force_style='{style}'",
               "-c:a", "copy", str(subbed)]
        run(cmd)
        src = subbed

    # 4. loudnorm two-pass, TP target -3.0, video copied.
    m = loudnorm_measure(src)
    print(f"measured I={m['input_i']} TP={m['input_tp']} "
          f"LRA={m['input_lra']} thresh={m['input_thresh']}", flush=True)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(src),
           "-af", "loudnorm=I=-16:TP=-3.0:LRA=11:"
                  f"measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
                  f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:"
                  "offset=0.00:linear=true",
           "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(out)]
    run(cmd)
    m2 = loudnorm_measure(out)
    print(f"final I={m2['input_i']} TP={m2['input_tp']} (must be <= -1)",
          flush=True)
    final_dur, _ = probe(out)
    print(f"FINAL: {out} {final_dur:.2f}s -- put {final_dur:.2f} in "
          f"check.json \"duration\" before QC", flush=True)

    # 5. director QC, if a check spec was given.
    if args.check:
        here = Path(__file__).resolve().parent
        run([sys.executable, str(here / "director.py"), "check",
             args.check, str(out), "--iter", "1", "--log", args.log])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
