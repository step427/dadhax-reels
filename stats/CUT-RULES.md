# CUT RULES — read before you cut. Generated; never hand-edit.

_Written by `publisher/craft_report.py` on **2026-12-31** from **408** posted reels (median retention = share of the reel actually watched). Rewritten every run, so a hand edit dies at the next one — change the data or the code. Full tables: `CRAFT.md`. **Where this file and SAM-PLAYBOOK.md disagree, this file wins.**_

**Stale check:** if that date is more than 8 days old, say so in the delivery, then run `python publisher/stats.py && python publisher/craft_report.py` and COMMIT both files — an uncommitted re-run is erased by the next checkout (the n=100 run was, 9/08).

## Levers, biggest first

1. **duration** — **LEVER** — favour **under 20s**, 36 pts over over 70s; views agree. under 20s 49% (n=192) · 20-35s 33% (n=100) · 35-50s 28% (n=65) · 50-70s 27% (n=36) · over 70s 13% (n=15). % watched falls with length by construction, so this lever trims FILLER (dead air, repeats, false starts, asides), never a complete beat (Nick, 2026-12-10).
2. **topic** — **LEVER** — favour **utility**, 16 pts over talk; views agree. utility 46% (n=249) · meta 36% (n=16) · talk 30% (n=143)
3. **fresh/catalog** — **LEVER** — favour **back-catalog**, 11 pts over fresh; views agree. back-catalog 46% (n=190) · fresh 35% (n=218)
4. **cover** — **NO LEVER** — 2 pts is noise; spend no effort here. default cover 41% (n=232) · custom cover 39% (n=176)
5. **collab** — **TOO THIN** — not enough posts on both sides to act on. solo 40% (n=402) · collab 36% (n=6, thin)

## Length inside each topic (read this before using the duration lever)

| topic | length | n | % watched | seconds watched | median views | reach 1,000 views |
|---|---|---|---|---|---|---|
| utility | under 20s | 138 | 53% | 7.8s | 1014 | 50% |
| utility | 20-35s | 48 | 42% | 10.8s | 569 | 40% |
| utility | 35-50s | 38 | 38% | 15.3s | 698 | 47% |
| utility | 50-70s | 20 | 37% | 19.2s | 1286 | 55% |
| talk | under 20s | 49 | 44% | 6.8s | 149 | 6% |
| talk | 20-35s | 46 | 29% | 7.4s | 145 | 4% |
| talk | 35-50s | 24 | 24% | 8.9s | 140 | 0% |
| talk | 50-70s | 15 | 16% | 9.9s | 111 | 0% |

_Never shorten a complete how-to to win % watched: compare seconds and views in its own topic first._

**Standing exception — hands-and-tools how-tos run 35-60s** (Nick, 2026-10-05). The duration lever above is % watched; for utility, watch seconds grow with length. Rules: Rook `_Skills/reel-loop.md` §3a.

**Beats before seconds** (Nick, 2026-12-10). Length is an OUTPUT. Cut filler first. Then every beat left must be one of: hook, a step/point, proof, payoff, CTA. If it is, it stays, even past the ceiling; Sam names each over-ceiling beat in the verdict. Still over 60s with every beat earning its place = split into Part 1/Part 2 or long-form, never a silent trim.

_LEVER = at least 5 pts between two buckets that each have 10+ posts. Thin buckets are shown so you can see them coming, never acted on._
