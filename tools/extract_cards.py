#!/usr/bin/env python3
import re, sys
from paths import FACTS, CARDS

t = FACTS.read_text()
i = t.index("\n# CARDS")
block = t[i:]
parts = re.split(r"^ch: (\d{3})\n", block, flags=re.M)
if len(parts) < 3:
    sys.exit("FAIL: no card blocks found")

n = 0
for j in range(1, len(parts), 2):
    num, body = parts[j], parts[j + 1]
    (CARDS / f"{num}.md").write_text(f"ch: {num}\n" + body.rstrip() + "\n")
    n += 1

if n != 35:
    sys.exit(f"FAIL: extracted {n} cards, expected 35")

FACTS.write_text(t[:i].rstrip() + "\n\nCards live in `cards/`, one file per chapter.\n")
print(f"extracted {n} cards; 002-005 still to build (R-022)")