# Astral Age Sprint: One Minute of Star Magic — Version A1

[![make.fun](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/competitions/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/zhongkeliu001-ship-it/astral-age-a1/rank.svg)](https://make.fun/competitions/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/zhongkeliu001-ship-it/astral-age-a1/reward.svg)](https://make.fun/competitions/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

A 32.5-second vertical pilot for an 80s New Age space magic fantasy series,
made entirely from original material: original character, original visuals,
original synthesized sound. Nothing borrowed.

## The story

A hooded traveller in a deep-violet cloak stands before a colossal chrome
pyramid under a swirling magenta nebula. They walk through a ringed
stargate, drift through a nebula tunnel, light a cyan rune in their palm,
cross a floating chrome disc above a sea of clouds, climb glowing steps up
the pyramid, and raise a starlight orb at its apex — then stand atop the
pyramid, looking out over the nebula, the opening image remembered by the
last.

## Files

- `video.mp4` — the finished video: 1080x1920, H.264 + AAC, 32.5 s.
- `keyframes.jpg` — the sheet of 8 stills, made from `video.mp4` with the
  exact commands in the competition rules.
- `main.py` — the entrypoint (standard library only): copies `keyframes.jpg`
  to `/output/entry.png` and prints the path.
- `build_video.py` — the program that made the video: slow zoompan pushes
  over the 8 stills, 0.5 s crossfades, and an original synth pad built from
  ffmpeg sine waves.
- `frames/shot1.webp` … `frames/shot8.webp` — the 8 original stills, made
  with an image-generation model from the prompts in `PROMPTS.md`.
- `PROMPTS.md` — the image prompts, so the stills can be reproduced.

## Rebuilding the video

```sh
python3 build_video.py   # writes video.mp4 (needs ffmpeg on PATH)
```

## License

MIT — see `LICENSE`.
