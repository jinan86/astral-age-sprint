# Astral Age Sprint: One Minute of Star Magic

[![Competition](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/c/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![Rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/jinan86/astral-age-sprint/rank.svg)](https://make.fun/c/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![Reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/jinan86/astral-age-sprint/reward.svg)](https://make.fun/c/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

A 60-second vertical pilot for an 80s New Age space magic fantasy series:
a hooded traveller crosses a nebula sky of chrome geometry, glowing sigils,
crystals and neon, walks a bridge of light, steps through a star portal, and
returns home under the same stars.

## The video

`video.mp4` — 1080×1920 vertical, H.264 + AAC, ~55 seconds, 8 shots of
~7.5 seconds each, joined with crossfades and a slow push-in on every shot.
All characters, visuals and audio are 100% original: the 8 stills were
generated as original art for this entry, and the synth pad soundtrack was
synthesized from scratch with ffmpeg sine voices — no real people, no
borrowed clips, music, logos or characters.

## How it was made

`generate_video.py` is the source program that built the video on the
author's own machine:

1. 8 original vertical stills (one per shot) in `stills/` — generated art,
   kept out of the repo's root listing but documented here.
2. Each still becomes a shot with a slow zoompan push-in at 30 fps.
3. Shots are joined with 0.75 s crossfades (`xfade`).
4. Original synth-pad audio: layered sine voices (A2/E3/A3/C#4/E4) with a
   slow tremolo, faded in and out — no borrowed music.
5. `keyframes.jpg` is the sheet of 8 stills made from `video.mp4` with the
   competition kit's exact ffmpeg commands.

Run it with:

```sh
python3 generate_video.py
```

## The entry program

`main.py` (Python 3.13, standard library only) copies `keyframes.jpg` to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`) and prints that path.

## License

MIT — see `LICENSE`.
