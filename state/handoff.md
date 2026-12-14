# Handoff protocol

## Authority ladder
_facts.md > chapter-map.md (figures) > ledger.md (breaks) > names.md >
cast files > beats.md / arcs.md > inventory.md.
A lower file never overrides a higher one. A higher file that is wrong is patched.

## One-writer rule
Only the audit chat writes _facts.md. Drafting chats write cards/ and volumes/ only.

## Patch markers
Every edit to a locked file carries a PATCH block: file, line, old, new, forcing authority.
No silent edits.

## Gates
Pre-draft: names.py, moon.py, check_ledger.py, props.py, verify_state.py — all exit zero.
Post-draft: the same five, plus a wc/sex/dlg/desc split against the card.
A chapter that misses its split is revised, not accepted.

## Definition of done
Card matches map on every figure. Every prop has a hand. Every name is in names.md
and past its first-use chapter. Five tools green. Split on target. Patch log current.

## Statuses
open, ruled, closed, blocked, wontfix.
A fresh chat may move ruled→closed or open→ruled. It may not add items.
It may not re-open a ruled item.
EOF