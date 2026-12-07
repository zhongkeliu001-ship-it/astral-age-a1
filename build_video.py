#!/usr/bin/env python3
"""Build video.mp4 for "Astral Age Sprint: One Minute of Star Magic" (version A1).

Concept (A1): a hooded traveller in a deep-violet cloak, a giant chrome
pyramid, and a magenta/cyan nebula. Story arc, 8 shots:
  1. Opening: traveller before the chrome pyramid, magenta nebula, rune circle
  2. Walking toward a chrome ring stargate
  3. Floating through a nebula tunnel
  4. Lighting a cyan rune in their palm
  5. Standing on a floating chrome disc above a nebula sea
  6. Climbing glowing steps up the pyramid
  7. At the apex, raising a starlight orb
  8. Finale: traveller atop the pyramid, bookending shot 1

The 8 stills (frames/shot1.webp .. shot8.webp) are original images made with
an image-generation model from the prompts in PROMPTS.md. This script turns
them into a real video: each still plays for 4.5 s with a slow zoompan push
(in/out alternating), joined by 0.5 s crossfades, for a 32.5 s vertical
1080x1920 H.264 video. The soundtrack is an original synth pad made with
ffmpeg's sine generator only -- no borrowed music.

Usage:  python3 build_video.py [--frames DIR] [--out video.mp4]
Requires ffmpeg on PATH. Deterministic: same inputs give the same video.
"""

import argparse
import subprocess
import sys
from pathlib import Path

FPS = 30
SHOT_SECONDS = 4.5
XFADE_SECONDS = 0.5
WIDTH = 1080
HEIGHT = 1920
N_SHOTS = 8

# Zoom direction per shot: True = slow push in, False = slow pull out.
ZOOM_IN = [True, False, True, False, True, False, True, False]

# Original synth pad: an A-major-ish chord stack (Hz), mixed and swelled.
PAD_FREQUENCIES = [110.00, 164.81, 220.00, 277.18, 329.63, 440.00]


def total_duration() -> float:
    return N_SHOTS * SHOT_SECONDS - (N_SHOTS - 1) * XFADE_SECONDS


def build(frames_dir: Path, out_path: Path) -> None:
    frames = [frames_dir / f"shot{i}.webp" for i in range(1, N_SHOTS + 1)]
    for f in frames:
        if not f.is_file():
            raise SystemExit(f"missing frame: {f}")

    duration = total_duration()

    cmd: list[str] = ["ffmpeg", "-v", "error", "-y"]
    for f in frames:
        cmd += ["-loop", "1", "-i", str(f)]

    # Audio: one sine source per pad frequency.
    for freq in PAD_FREQUENCIES:
        cmd += [
            "-f", "lavfi",
            "-i", f"sine=frequency={freq}:duration={duration}:sample_rate=48000",
        ]

    fc: list[str] = []
    # Video: scale up 2x, then zoompan for a smooth slow push/pull.
    for i, zoom_in in enumerate(ZOOM_IN):
        if zoom_in:
            z = "min(1+0.0012*on,1.15)"
        else:
            z = "max(1.15-0.0012*on,1.0)"
        fc.append(
            f"[{i}:v]scale={WIDTH * 2}:{HEIGHT * 2},"
            f"zoompan=z='{z}':d={int(SHOT_SECONDS * FPS)}:"
            f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
            f"s={WIDTH}x{HEIGHT}:fps={FPS},"
            f"trim=0:{SHOT_SECONDS},setpts=PTS-STARTPTS[v{i}]"
        )
    # Chain 0.5 s crossfades; xfade offsets are 4.0, 8.0, ... seconds.
    prev = "v0"
    for i in range(1, N_SHOTS):
        out_label = f"x{i}" if i < N_SHOTS - 1 else "vout"
        fc.append(
            f"[{prev}][v{i}]xfade=transition=fade:"
            f"duration={XFADE_SECONDS}:offset={4.0 * i:.1f}[{out_label}]"
        )
        prev = out_label
    fc.append(f"[{prev}]format=yuv420p[vfinal]")

    # Audio: mix the sines, gentle lowpass, slow tremolo swell, fade in/out.
    audio_inputs = "".join(f"[{N_SHOTS + j}:a]" for j in range(len(PAD_FREQUENCIES)))
    fc.append(
        f"{audio_inputs}amix=inputs={len(PAD_FREQUENCIES)}:normalize=0,"
        f"volume=0.35,lowpass=f=1200,tremolo=f=0.1:d=0.3,"
        f"afade=t=in:st=0:d=3,afade=t=out:st={duration - 3:.1f}:d=3[aout]"
    )

    cmd += [
        "-filter_complex", ";".join(fc),
        "-map", "[vfinal]", "-map", "[aout]",
        "-c:v", "libx264", "-preset", "medium", "-crf", "20",
        "-c:a", "aac", "-b:a", "128k",
        "-movflags", "+faststart",
        "-t", f"{duration:.1f}",
        str(out_path),
    ]
    subprocess.run(cmd, check=True)
    print(f"wrote {out_path} ({duration:.1f}s, {WIDTH}x{HEIGHT})")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frames", default="frames",
                        help="directory holding shot1.webp .. shot8.webp")
    parser.add_argument("--out", default="video.mp4",
                        help="output video path")
    args = parser.parse_args(argv)
    build(Path(args.frames), Path(args.out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
