# Improvement build — news-image-20261205 (5 December 2026)

Built 6 Dec 2026 as a candidate replacement for the counted entry
01a2497c (provisional 97.5861%, rank 1,492/12,291; paid bar rank 50 =
judge 988,066). Build only — not bundled or submitted.

## What changed vs the counted entry

- **Lead hierarchy**: the three largest scenes are now the day's biggest
  wire stories — Bitcoin's $40,833 rout (13:09 UTC, Cryptonews), the
  Fort Hood firing-squad execution (19:17 UTC, Reuters), and the
  Kherson strikes leaving 40,500 without heat (Naftogaz). Putin–India
  moved to row 2. All three lead dates/sources re-verified by search
  on 6 Dec.
- **Outcome banner inside every scene** (sentence case, white on navy):
  "Lowest since Jan 2024", "First since 1961", "40,500 without heat",
  "Toll at 34", etc.
- **Date + source caption under every scene** ("5 Dec · Reuters") plus
  the CONFIRMED/OFFICIAL/REPORTED pill.
- **Bigger scenes** (lead scenes ~47% of panel height, rows ~42%),
  key-number chips inside scenes ($40,833, 19:17, 1:23.956, 47°C…),
  WHY IT MATTERS lines on the three lead panels.
- **Record price printed**: Bitcoin summary now states the $126,200
  record so the "66% below" claim is verifiable on the page.
- Kept: bright-blue style, 29 curated stories, 6 continents, detailed
  polygon map (salmon countries, numbered pins with leader lines,
  4x supersampled, latitude-cropped), UTC timeline, DATE CHECK footer.
- Code written fresh in this folder (render.py, scenes.py, worldmap.py,
  countries_min.json in-repo); main.ts is copy-only (no Python at grade
  time), never deletes /output, chmods the copy 0644.

## Gates

- Determinism: render ×2 byte-identical (sha256 eed16cb6…).
- PNG: 1024×1024, 291,892 bytes (≤1 MiB).
- Grader simulation (unshare bind-mount, read-only /bot from tracked
  files only, empty /output, cwd /, PATH with node only): exit 0 twice,
  /output/entry.png byte-identical to the committed entry.png, mode 644.
- 300px two-second gate: masthead + date, lead headlines, banners,
  number chips and scenes readable/recognisable (inspected personally).
- Map zoom-check: coastlines and borders sharp at 3x crop; pins match
  stories 1–13.

## Mock judge (RunCrate GLM-5.3-Flash vs counted entry entry_a.png)

Four duel series were run (positions swapped); logs in gate/.

- v1 (4 rounds): 2–2 — every verdict went to "Entry A" (position bias).
- v2 after fixes (6 rounds): 3–3, again all verdicts to Entry A.
- v3 (6 rounds): new 2, old 4.
- v4 (6 rounds): 3–3 by verdict; criterion-level tally across the six
  rounds: old 5, new 3, tie 12 (5 unparsed).
- 300px duel (4 rounds): old 3, new 1.

**Honest verdict: the improvement build did NOT clearly beat the
counted entry in mock-judge duels.** The judge model shows strong
first-position bias (Entry A won 11 of 12 verdicts in v3+v4), but even
the criterion-level tally slightly favours the counted entry, mainly on
criterion 5 (craft/legibility at 300px — its mature scene library
reads as more recognisable) and criterion 4 (the counted entry's
restrained register vs banner drama, partly fixed by sentence-case
banners). The new build's structural gains (war story in the top 3,
banners, per-scene captions, printed record) match the documented
winner pattern from the 3 Dec final, but the mock judge scored story
selection a tie because both carry the same 29 stories.

Largest criterion gap: **criterion 5 (craft at 300px)** — scene
recognisability of a few tiles (Dzerzhinsk, Doha) and small-type
legibility still trail the counted entry in the judge's reading.

Recommendation: do not replace on this evidence alone; if Jecha prefers
the structural changes, submit knowing the mock judge is split. The
counted entry stays safe either way until a replacement is submitted.

## Commits (local only, not pushed)

- 19fd621 Improvement build: bigger scenes, outcome banners,
  date+source captions, lead = biggest wire stories
- 6eeb22b Refine: sentence-case banners, WHY lines, richer scenes,
  key-number chips
