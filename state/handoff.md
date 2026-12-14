# Handoff — 2026-12-14

## Position
Bible reconciliation, second pass. Gate was red at 36 items; all 36
reconciled and 37 closed. Gate clean ONLY after the tool swap below.
ch1 drafted, short, filed short by decision. ch4 rebuilt. 005.md
built. Nothing drafted past ch1.

## Authority
`_facts.md` highest. `bible/chapter-map.md` authoritative for chapter
figures. `bible/ledger.md` wins for the break table. `bible/beats.md`
wins over any card. Where a card disagrees with the map, the map
wins. Where a cast file disagrees with `_facts.md`, `_facts.md` wins
and the cast file is corrected — except §9/§10, where the cast files
were the evidence and `_facts.md` was corrected.

## Applied this session
Items 1-37. Substance, not hygiene:
- §9/§10 body swap fixed in `_facts.md` — three fields each, both
  directions. Cast files untouched.
- Map break table replaced wholesale with the ledger's eight. Ledger
  ratchet assertion un-inverted. Three "four" → "eight".
- Map POV "except five" → "except four". Ch32/ch34 both orb-free.
  Ch13 moon → decaying.
- `names.md` and `_facts.md` first-use reconciled to §17c, then §17c
  corrected on Alice to ch15.
- Withhold window fixed to ch24-37. Yi Ran "Yu" in the dark restored.
- §6 "It's fine" restored. §6 cock description to cast values.
- Jia Bao circumcision, hip tattoo, coaxing line added to cast.
- Xiao He, Ah Feng, Ah Rou, OM: §13-§16 won, cast files corrected.
- `beats.md` header to three-to-six, extended to ch8, ch1 replaced
  with the six-beat form. 001.md regenerated to match.
- `inventory.md`: library glass, library door, laptop added; ch28
  detent; eceptor truncation; hammer blood scoped to the third unit.
- `cast-index.md` Du Lan/Kang Rui chapter lists; eight-vs-Ah Rou line.
- `arcs.md` retitled, "eight" → "nine".
- 005.md built. 004.md rebuilt. `volumes/ch001.md` filed.

## Accepted consequences
- Ah Rou's golden read is gone. Grey only. The Bund-variant tell rides
  Ah Feng's violet flush alone. §3b unchanged.
- Alice is on the page by name in ch15, one chapter before §17c said.
  Forced by the emitter chain.
- `beats.md` header is three to six. 001 is six beats and the
  orgy-as-scenery beat is folded into beat 5.

## Tools
Replacing: `paths.py` (volumes in `md_files`, `VOLUMES`,
`volumes_files`), `mkmanifest.py` (fails on empty volumes),
`verify_state.py` (orphan-volume check). Deleting fourteen one-shots.
Keeping `props.py`, `props_custody.py`, `readd_custody.py`,
`sync_budgets.py`, `trim_props.py`.

`mkburndown.py` is deleted. `state/burndown.json` is hand-maintained
from here. Nothing regenerates it. `verify_state.py` catches schema
and count, not content.

## Workdir of files
cd /workspaces/bloom/state/handoff.md
cd /workspaces/bloom/_facts.md
cd /workspaces/bloom/bible/ledger.md
cd /workspaces/bloom/bible/chapter-map.md
cd /workspaces/bloom/bible/names.md
cd /workspaces/bloom/tools/paths.py
cd /workspaces/bloom/tools/mkmanifest.py
cd /workspaces/bloom/tools/verify_state.py

## Hard-won lesson
Unchanged: line anchors, `paths.sub`, report every miss, exit non-zero
at the end. New: a one-shot script that dies on the first miss is
worse than no script, because it leaves the tree half-applied and the
half is invisible.

## Open
- VERIFICATION QUEUE. These were "correct the lower file to match the
  higher" and can silently half-land: 1, 12, 14, 16, 17, 18, 19, 20,
  21, 22, 23, 24, 26, 31, 32. Check each landed.
- ch1 is ~1,850 of 3,000. Short in the middle. Filed short
  deliberately; expansion is total replacement, not append.
- Two ch1 flags unresolved: card beat 6 says the six others come out
  WITH him and the draft has them already outside; the exit hook
  speaks Yi Ran's name and the `names.md` ch1 exception is registered
  for a photograph, "spoken and not addressed."
- `volumes/` naming is settled as `volumes/chNNN.md`. Whether a volume
  counts as "drafted" in burndown is not settled.
- 005.md exists and is not drafted. ch4 is rebuilt and not drafted.
- `arcs.md` stops at 3 and is titled complete-through-3. `beats.md`
  now runs to ch8. They are out of step.
- Item 23 stripped the only golden read before ch22. If it comes back
  it is a §3b ruling.

## Next
1. Tool swap, manifest, verify.
2. Verification queue.
3. Expand ch1 to length. Total replacement.
4. Draft ch4.
5. Draft ch5.
6. Arcs 4+.

## Appendix A — the 36-item audit
1. §9/§10 body swap half-done in `_facts.md` — three fields each,
   both directions.
2. 005.md missing.
3. Map break table wrong; ledger's eight are the real decreases.
4. Ledger ratchet assertion inverted.
5. Ledger says "four" and lists eight, twice, plus the note.
6. Map POV says "except five" and lists ch32 as Cheng Yu.
7. Map says ch32 is the only orb-free chapter; STYX holds ch34.
8. Map ch13 moon `waning`; day 100 is in the decaying window.
9. §17b "No minor survives past Ch 4."
10. §17b "named survivors of the lecture theatre."
11. §17b "written out at the end of Arc 3."
12. First-use conflicts names.md vs §17: Alice, OM, Xiao Yi Xing,
    Cerebus, Tan Wei.
13. §10 has no consent register; duplicates §8 verbatim.
14. §13/§14 CORRECTIONS LOGs deny Lian Hua glasses and claim grey
    knees for Yi Ran.
15. cast/lian-hua.md has no ring band.
16. Withhold window three ways: §7 Arc 15-25, cast ch15-30,
    profile-rule Arc 15.
17. §7 "Yu" in the dark vs cast "never a short form."
18. §6 "never says he is fine" vs cast/voice "It's fine" as a tell.
19. §6 cock description vs cast.
20. §8 Jia Bao circumcision, hip tattoo, coaxing line absent from cast.
21. §13 Xiao He vs cast: height, hair, circumcision, port side, "mm",
    "Ran".
22. §14 Ah Feng vs cast: height, eyes, nose, marks, tells, all six
    tics.
23. §15 Ah Rou vs cast: stripe, laugh, Big Brain start, golden orbs.
24. §16 OM vs cast: pubic hair, sounds, tells, tics, no consent
    register, no notes.
25. §17 lists Qiu Lan four times.
26. beats.md ch1 six beats vs 001.md eight.
27. inventory has no library glass, library door, or generic laptop.
28. inventory ch28 "used, full" vs the second-detent charge line.
29. inventory emitter description ends "`eceptor`."
30. inventory hammer blood on the wrong unit.
31. cast-index Du Lan `ch2, ch4` and Kang Rui `ch2, ch4` both short.
32. cast-index "all eight dead by ch22; Ah Rou infected and does not
    die."
33. names.md Alice host ID ch15 vs §17 ch16.
34. names.md OM "the organisation" from ch9; no card uses it.
35. arcs.md titled 1 to 3 and stops at 3.
36. arcs.md Arc 3 "eight chapters catching up"; it is nine.
37. Jia Bao first use ch2 vs beats ch1 and 001.

## Appendix B — ch4 rebuild (in cards/004.md)
Six beats, day 5, 16:00, waning, 900/1200/900. The bolt is Kang Rui's
and the blood on it is his. Du Lan is not counting. The phone is
closed and put face-down — last use of the prop. Yi Ran seen through
library glass, door barred her side until morning. sex_blocks 1, 5,
6. props: water count, service lane, bolt, library glass, library
door, phone.