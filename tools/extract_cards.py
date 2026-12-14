#!/usr/bin/env python3
import re, sys
from paths import FACTS, CARDS

t = FACTS.read_text()
if "\n# CARDS" not in t:
    sys.exit("FAIL: no # CARDS block in _facts.md (already extracted?)")
i = t.index("\n# CARDS")
parts = re.split(r"^ch: (\d{3})\n", t[i:], flags=re.M)
if len(parts) < 3:
    sys.exit("FAIL: no card blocks found")

expected = {1} | set(range(6, 41))
got = set()
for j in range(1, len(parts), 2):
    num, body = parts[j], parts[j + 1]
    (CARDS / f"{num}.md").write_text(f"ch: {num}\n" + body.rstrip() + "\n")
    got.add(int(num))

if got != expected:
    sys.exit(f"FAIL: got {sorted(got)} expected {sorted(expected)}")

FACTS.write_text(t[:i].rstrip() + "\n\nCards live in `cards/`, one file per chapter.\n")
print(f"extracted {len(got)} cards; 002-005 still to build (R-022)")