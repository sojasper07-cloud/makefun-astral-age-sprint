# Astral Age Sprint — One Minute of Star Magic

Entry for the make.fun bounty **"Astral Age Sprint: One Minute of Star Magic"**
(https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

A 40-second vertical (720×1280) silent video in a 1980s New Age space-magic
fantasy style: a lone stargazer with a lantern, star charts, constellations,
nebulae, a shooting star, aurora over a star lake, a spiral galaxy, and the
dawn of stars. All visuals are original and procedurally drawn in code
(Python + PIL + ffmpeg) — no existing characters, no existing IP, no photos.

## Files

| File | What it is |
|---|---|
| `video.mp4` | The entry video: 40 s, 720×1280 vertical, H.264, silent |
| `keyframes.jpg` | 1004×886, 4×2 grid of the 8 still frames from the video |
| `main.py` | The entry program: reads `keyframes.jpg`, writes `output/entry.png` |
| `stills/` | The 8 source frames (720×1280 each) |
| `output/entry.png` | Collage produced by `main.py` (1024×886, < 1 MiB) |

## How the entry program works

```sh
python3 main.py
# writes output/entry.png (1024x886, 8-frame collage) and /output/entry.png
# when that location is writable
```

`main.py` needs only Pillow (`pip install pillow`). It slices `keyframes.jpg`
into its 8 cells, resizes each to 256×443, and re-assembles the 4×2 collage
the judge scores. The judge looks at the 8 still frames, not the video itself.

## Storyboard (8 shots, 5 s each)

1. Milky Way over the hill — the stargazer lights her lantern
2. The star chart — constellations drawn in light
3. Nebula dream — violet and teal clouds, crescent moon
4. Shooting star — one wish streaks past the moon
5. The crane constellation — the stargazer's sign in the sky
6. Aurora over the star lake — ribbons of light on still water
7. The galaxy portal — a spiral of stars opens
8. Dawn of stars — the morning star answers, the sky turns gold

## Submission

This repo is the entry. To submit on make.fun, submit this public repo
and its commit; the entry must be signed with the payout Solana wallet
(the repo owner signs it on make.fun — no wallet is connected from here).
