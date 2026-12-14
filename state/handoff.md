# Handoff — 2026-12-14

## Position
Bible reconciliation. Gate clean. 39 cards, no custody gaps, no
field-vs-beat failures. Nothing drafted.

## Authority
`_facts.md` is highest. `bible/chapter-map.md` is authoritative for
chapter figures. `bible/ledger.md` wins for the break table. Where a
card disagrees with the map, the map wins.

## Applied this session
R-001..R-031. Highlights: §9/§10 body swap folded into `_facts.md`
and the patch block removed; all cast ages corrected to `_facts.md`;
name table first-use column rebuilt; `nude anchor` heading added to
all 11 cast files; R-019; R-021; beats ch1 rewritten to the lecture
hall; cards extracted to `cards/`; 002-004 built; emitter chain
repaired (acquisition moved to ch15, Caesar use moved to ch21, ch27
fire added); Caesar kill staged in ch21 beats 10-11; all 36 card
budgets synced to the map.

## Tools
`paths.py` (shared `sub`, `norm`, `report`), `props.py` (field-vs-beat,
hard), `props_custody.py` (inventory chain, advisory), `readd_custody.py`,
`custody.py`, `mkmanifest.py`, `verify_state.py`, `sync_budgets.py`.

## Hard-won lesson
Source wraps mid-phrase. Never match on a full sentence. Use
`append_to_beat`-style line anchors or `paths.sub` (whitespace-
insensitive). Scripts must report all misses and keep going, not die
on the first.

## Open
- I28 card budgets were wrong in 35 cards — closed by R-032, verify
  `sync_budgets.py` ran.
- ch4 beats are four lines for 3000 words. Thin. Needs a pass.
- `beats.md` header says ch1-ch5 and stops at ch5.
- R-022 closed; no card is missing.

## Next
1. Expand ch4 beats.
2. Extend `beats.md` past ch5.
3. Draft ch1.
