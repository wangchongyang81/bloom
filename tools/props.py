#!/usr/bin/env python3
import re, sys
from paths import BIBLE, CARDS, norm

fail = []
cards = sorted(CARDS.glob("*.md"))
if not cards:
    sys.exit("FAIL: no cards")

chapters = set()
for line in (BIBLE / "chapter-map.md").read_text().splitlines():
    m = re.match(r"^(\d+)\s", line)
    if m:
        chapters.add(int(m.group(1)))
if not chapters:
    sys.exit("FAIL: chapter map parsed to zero")

for card in cards:
    text = card.read_text()
    m = re.search(r"^props:\s*(.+)$", text, re.M)
    if not m:
        fail.append(f"{card.name}: no props field")
        continue
    body = norm(text[:m.start()]).lower()
    for prop in [p.strip() for p in m.group(1).split(",") if p.strip()]:
        if norm(prop).lower() not in body:
            fail.append(f"{card.name}: prop {prop!r} not in any beat")

for line in (BIBLE / "inventory.md").read_text().splitlines():
    m = re.match(r"^\s*ch(\d+)\s", line)
    if m and int(m.group(1)) not in chapters:
        fail.append(f"inventory: ch{m.group(1)} not in chapter map")

if fail:
    print(f"FAIL {len(fail)}")
    [print(" ", f) for f in fail]
    sys.exit(1)
print(f"OK {len(cards)} cards, {len(chapters)} chapters")