# Handoff

A fresh session gets a lean paste set. Do not paste the whole bible —
it is ~35k tokens and leaves no room to draft.

## Tier 1 — every fresh session, in this order
0. `_facts.md` — LOCKED CANON, outranks every bible file. 3,080
   lines, fetch and grep it, do not read it whole. Six signed
   rulings; R6 is below the fold and unseen.
1. `tools/PATCHES.md`
2. `voice/voice.md`
3. `state/continuity.md`
4. `bible/names.md`
5. `bible/chapter-map.md`
6. `bible/inventory.md`
7. `bible/ledger.md`
8. The current card, e.g. `cards/ch-00N.md`
9. The previous chapter's prose, e.g. `volumes/v01/ch-00(N-1).md`

## Tier 2 — only the cast files the current card names
Pull from `cast/`. Never paste a character who is not in the card.

## Tier 3 — only when the card touches them
`bible/arcs.md`, `bible/beats.md`, `bible/cast-index.md`,
`bible/profile-rule.md`.

## Opening message
> First job: reconcile the bible against `_facts.md` rulings R1-R6
> and report conflicts before drafting.
>
> Continue the bloom novel. Read the pasted files in the order given.
> Current chapter is N. Run the four gates before drafting and after.
> Do not modify tools/ or bible/ without reading PATCHES.md first.

## Never paste
`tools/*.py` in full unless debugging a gate. The patch log is enough.