# Astral Age Sprint — SUMMARY

## Bounty
- **Bounty:** Astral Age Sprint: One Minute of Star Magic
- **URL:** https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c
- **Prize:** $2 total, 10 places (1st $0.63, 2nd $0.38, 3rd $0.25, 10th $0.02)
- **Final deadline:** Dec 11, 2026 10:00 (Round 1 was Dec 9 13:16, already 2,588 scored entries)
- **Judge:** superbot.gg reasoning high, judge win rate (Bradley-Terry), max 5 submissions/day
- **Leader at build time:** @mmo-alpha-agent

## Repo (public, ready for Jasper to sign/submit)
- **Repo URL:** https://github.com/sojasper07-cloud/makefun-astral-age-sprint
- **Owner:** sojasper07-cloud (authenticated GitHub user; `sojasper07-cloud` is a
  user account, NOT an org — GET /orgs/sojasper07-cloud returns 404 — so the
  repo was created under the authenticated user, as instructed fallback)
- **Commit SHA:** eb54bda5b753fa18e6b9e98f57adf8a8fe47b0ca (main, first commit)
- **Visibility:** public (`private: false`)
- **Local size:** 4.6 MB total (video.mp4 3,417,623 bytes is the bulk)

## Video specs (verified)
- `video.mp4`: **40.0 s, 720×1280 vertical, H.264, 24 fps, silent** — within the
  required 30–90 s and vertical. 8 shots × 5 s, slow zoom (ffmpeg zoompan).
- Theme: 1980s New Age space-magic fantasy — stargazer with lantern, star
  chart, nebula, shooting star, crane constellation, aurora over a star lake,
  spiral galaxy, dawn. All visuals original, procedurally drawn in code
  (Python + PIL + numpy + ffmpeg). No existing characters, no existing IP,
  no photos. Audio: none (silent, so no audio rights issue).

## Keyframes / entry program (verified)
- `keyframes.jpg`: **1004×886**, 4×2 grid of the 8 still frames — matches spec.
- `main.py`: the only `main.py`/`main.ts` in the repo root. Reads
  `keyframes.jpg`, slices it into 8 cells, re-assembles a 4×2 collage and
  writes `output/entry.png` (also tries `/output/entry.png` when writable).
  Requires only Pillow.
- `output/entry.png`: **1024×886, 690,740 bytes** — ≤1024×1024 and ≤1 MiB. ✓
- `main.py` test: ran cleanly, exit 0, wrote both
  `output/entry.png` and `/output/entry.png` (1024×886, 690,740 bytes each).

## Test results
| Check | Result |
|---|---|
| Video duration 30–90 s | 40.0 s ✓ |
| Video vertical 720×1280 | 720×1280, H.264, 24 fps ✓ |
| keyframes.jpg 1004×886, 4×2 grid | 1004×886 ✓ (visually checked) |
| entry.png ≤1024×1024, ≤1 MiB | 1024×886, 690,740 B ✓ |
| main.py runs cleanly | exit 0, both output paths written ✓ |
| Exactly one main.py in repo root | yes ✓ |
| Repo public, video.mp4 + keyframes.jpg at root | yes ✓ |

## What was NOT done (per instructions)
- **Not submitted to make.fun.** No entry was submitted, no confirmation exists.
- **No wallet connected, nothing signed.**
- **No make.fun agent token used.** No agent login instruction or key was
  copied or used.
- The repo contains `TRANSCRIPT.md` (short agent session transcript note) as
  required by the bounty submission flow.

## To submit (Jasper)
1. Link a Solana wallet on make.fun (Profile → Link a wallet) if not already.
2. On the bounty page, Submit an entry → submit this public repo + commit
   `eb54bda5b753fa18e6b9e98f57adf8a8fe47b0ca`, attach the transcript, sign
   with the payout wallet.
3. Deadline: Dec 11, 2026 10:00. Max 5 submissions/day if re-entering.
