#!/usr/bin/env python3
"""Build Astral Age Sprint video from 8 generated stills.

Steps:
  1. Each still (1152x2048 webp) becomes a ~7.5 s shot with a slow
     zoompan (gentle push-in) at 30 fps, 1080x1920.
  2. Shots are joined with 0.75 s crossfades (xfade), total ~54.75 s.
  3. Original synth-pad audio is synthesized with ffmpeg sine sources
     (a slow A-major pad with detuned voices and tremolo, faded in/out)
     -- no borrowed music.
  4. Output: video.mp4 (H.264 + AAC, 1080x1920) next to this script.

Run: python3 generate_video.py
Requires: ffmpeg / ffprobe on PATH.
"""
import glob
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STILLS_DIR = os.path.join(HERE, "stills")
OUT = os.path.join(HERE, "video.mp4")
AUDIO = os.path.join(HERE, "audio.m4a")

FPS = 30
SHOT = 7.5            # seconds per shot
XFADE = 0.75          # crossfade duration
N = 8
W, H = 1080, 1920


def stills():
    files = sorted(glob.glob(os.path.join(STILLS_DIR, "media-generation-shot-*-0-*.webp")))
    if len(files) != N:
        sys.exit(f"expected {N} stills, found {len(files)} in {STILLS_DIR}")
    return files


def run(cmd, what):
    print("+", " ".join(cmd))
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-2000:])
        print(r.stderr[-4000:])
        sys.exit(f"{what} failed (exit {r.returncode})")


def build_audio(duration):
    """Original synth pad: layered sine voices, slow tremolo, fades."""
    freqs = [110.00, 164.81, 220.00, 220.55, 277.18, 329.63]  # A2 E3 A3 A3+ C#4 E4
    inputs = []
    filt = []
    for i, f in enumerate(freqs):
        inputs += ["-f", "lavfi", "-i", f"sine=frequency={f}:sample_rate=48000:duration={duration:.2f}"]
        filt.append(f"[{i}:a]volume=0.10,tremolo=f=0.1:d=0.6[a{i}]")
    filt.append("".join(f"[a{i}]" for i in range(len(freqs))) +
                f"amix=inputs={len(freqs)}:normalize=0,afade=t=in:st=0:d=3,"
                f"afade=t=out:st={duration - 3:.2f}:d=3,volume=0.8[aout]")
    cmd = ["ffmpeg", "-v", "error", "-y"] + inputs + [
        "-filter_complex", ";".join(filt), "-map", "[aout]",
        "-c:a", "aac", "-b:a", "128k", AUDIO]
    run(cmd, "audio synthesis")


def build_video(files):
    frames = int(SHOT * FPS)
    inputs = []
    filt = []
    for i, f in enumerate(files):
        inputs += ["-i", f]
        # gentle push-in: zoom 1.00 -> ~1.10 over the shot
        filt.append(
            f"[{i}:v]scale=1296:2304,zoompan=z='1+0.10*on/{frames}':"
            f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS},"
            f"format=yuv420p[v{i}]")
    # chain crossfades; offset of k-th xfade = k * (SHOT - XFADE)
    prev = "v0"
    total = SHOT
    for k in range(1, N):
        offset = k * (SHOT - XFADE)
        out = f"x{k}"
        filt.append(f"[{prev}][v{k}]xfade=transition=fade:duration={XFADE}:offset={offset:.2f}[{out}]")
        prev = out
        total += SHOT - XFADE
    filt.append(f"[{prev}]format=yuv420p[vout]")
    cmd = ["ffmpeg", "-v", "error", "-y"] + inputs + ["-i", AUDIO,
        "-filter_complex", ";".join(filt),
        "-map", "[vout]", "-map", "8:a", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart",
        "-t", f"{total:.2f}", OUT]
    run(cmd, "video assembly")
    print(f"wrote {OUT} ({total:.2f} s)")


def main():
    files = stills()
    total = N * SHOT - (N - 1) * XFADE
    build_audio(total)
    build_video(files)
    if os.path.exists(AUDIO):
        os.remove(AUDIO)


if __name__ == "__main__":
    main()
