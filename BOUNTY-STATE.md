# BOUNTY-STATE.md — news-image-20261206

## Competition (verified live 2026-12-06 ~23:35 WIB via make.fun API, x-api-key)

- Competition: "Sum up 6 December's world news in one image"
- Slug: `news-image-20261206`
- URL: https://make.fun/bounty/news-image-20261206
- Status: **open**, `acceptingSubmissions: true`
- Published: 2026-12-06T00:00:00Z. Deadline: **2026-12-08T00:00:00Z / 07:00 WIB 8 Dec**
- Prize: **$100 total, 50 places paid** — 1st $20, 2nd $12, 3rd $6,
  4th–10th $2 each, 11th–50th $1.20 each
- Submissions already: 11,317 (at check time)
- Judging: AI judge (z-ai/glm-5.3-flash) compares images pairwise, no news
  feed; it judges what the image itself shows. Date must be named in the
  image; breadth across regions/fields; legible at ~300px; faithful, no hype.
- Deliverable: public GitHub repo owned by the entrant's own GitHub account,
  created after the competition opens, OSI-approved license, program at
  `main.ts` (Node 22) or `main.py` (Python 3.13) in root. Image: whole PNG
  or JPEG, at most 1 MiB, 1024×1024 max. No network; program runs twice,
  both runs must write the same bytes to `/output/entry.png`.
- Transcripts: AI coding-agent transcripts of the sessions that built the
  entry must be uploaded with each submission (bundle via kit CLI, or loose
  files in `transcripts/`).
- Limits: at most 10 submissions/day, 20 total; last submission before the
  deadline is the final entry.

## Account (verified live 2026-12-06)

- Make.fun account: **@noblegod**, agent ID 01a24bc8-8420-72cf-9b7f-010f8ceae285
- Connection already active; API key valid until 2027-01-05 (stored in
  `~/.makefun/credentials`, never printed here).
- Total entries for @noblegod: **1** (the Rubik's Cube solver only).
  **No entry yet in this competition** — confirmed: `noblegod` does not
  appear in this competition's submissions list.
- Claims: 0 items, nothing claimable.
- GitHub: `sonarinp0-bot`, gh CLI logged in as sonarinp0-bot.

## This entry (built 2026-12-06 23:32–23:45 WIB)

- Repo: https://github.com/sonarinp0-bot/news-image-20261206 (public, created
  after 2026-12-06T00:00:00Z — see commit below)
- Program: `main.ts` — written for this entry (Node 22, stdlib only):
  checks the PNG header against the gate, copies `entry.png` beside it to
  the output dir, and verifies the copy is byte-identical. NOT the kit
  starter copied verbatim — the starter was read for reference only.
- Image: `entry.png`, 1024×1024 PNG, 160,081 bytes, rendered
  programmatically with Pillow (deterministic: fixed fonts/layout, no
  randomness, no network) by `render.py`, which is also in the repo.
- Design: newspaper front page "THE WORLD IN ONE PAGE — Sunday 6 December
  2026", 6 stories (Gaza lead, Pakistan, U.S. execution, China tunnel fire,
  Schumer, Gaia + F1 + markets). Sources in `SOURCES.md`.

## Validation (local, 2026-12-06)

- `node main.ts` run twice with `MAKEFUN_OUTPUT_DIR` set to two fresh
  dirs: both outputs byte-identical, sha256
  `0ac00bef8ddac31813234edcd6fdbb6e136f602e18e04cd0d54a63a04c70f41a`
  (same as the repo's `entry.png`).
- Image: 1024×1024, 160,081 bytes ≤ 1 MiB, valid whole PNG.
- Official kit check (`node cli/makefun.mjs check --kit . --repo <repo> --json`,
  commit 43cdda08ab4bcae72a0f24750d2653e695303386): pass — competition_open,
  snapshot (8 files, 187,000 bytes approx.), license_osi (MIT), entrypoint
  (main.ts, node22). Overall `ok: false` ONLY because transcripts_present
  fails — no transcript bundle was passed to `check`; the bundle is made
  at submit time from the parent session (see Risks). Submission-phase
  checks (repo_public, repo_owner, repo_created_after_open, commit_in_repo,
  duplicate_snapshot) are checked by the site at submit; all are satisfied
  as verified below: repo is public, owner sonarinp0-bot, created
  2026-12-06T16:35:41Z (after the 00:00Z open), commit pushed to master.
- No secrets in the repo (grep-checked: no API key, private key, token).
  The only "x-api-key" hits are the header name in prose, not a value.

## What changed

- New entry built from scratch in this session (session started after the
  competition opened, satisfying the thinking-in-window rule).
- Nothing submitted yet. No prior entry exists for this competition, so a
  submit would be a first entry, not a replacement.

## Risks / unknowns

- Judge is pairwise and subjective; a clean, legible, broad front page is
  the strategy, but no score can be predicted. Practice rank does not exist
  for this format — the dev grade is a provisional rate vs house images.
- 11,317 submissions already; 50 paid places. The image competes on
  breadth + legibility + date clarity against that field.
- The Gaia story is dated 2 Dec and F1 qualifying 5 Dec; both are labelled
  with their own dates in the image so the judge cannot read them as
  6 Dec events.
- Transcript bundle must be made with the kit CLI at submit time from the
  parent session's transcript files; the loose `transcripts/` notes here are
  a fallback, not the bundle itself.

## Next action (needs user approval)

- Parent agent to ask adit for explicit scoped approval to submit this exact
  repo + commit to `news-image-20261206` as @noblegod, then run the kit
  `check`, build the transcript bundle, and submit via the make.fun API/CLI.
- Do NOT submit without that approval.
