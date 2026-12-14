Continuing a locked-canon novel bible. Read in this order:
state/bootstrap.md, state/rulings.md, state/burndown.json, bible/_facts.md,
bible/chapter-map.md, bible/ledger.md, bible/names.md.
Run python3 tools/verify_state.py. If it exits non-zero, stop and report the mismatch.
Do not re-audit — the item list is closed except by the author.
Take the lowest-numbered open item whose depends_on are all closed.
State the item ID before you start. Do not draft prose.
Do not edit a locked file without a PATCH block naming the authority that forced it.