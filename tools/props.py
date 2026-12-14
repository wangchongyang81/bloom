#!/usr/bin/env python3
"""Every prop in a card must appear in that card's beat text. Every inventory
custody chapter must exist in the chapter map."""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CARDS = ROOT / "cards"
MAP = ROOT / "bible" / "chapter-map.md"
INV = ROOT / "bible" / "inventory.md"
fail = []

chapters = set()
for line in MAP.read_text().splitlines():
    m = re.match(r"^(\d+)\s", line)
    if m: chapters.add(int(m.group(1)))

for card in sorted(CARDS.glob("*.md")):
    text = card.read_text()
    m = re.search(r"^props:\s*(.+)$", text, re.M)
    if not m:
        fail.append(f"{card.name}: no props field"); continue
    body = text[:m.start()]
    for prop in [p.strip() for p in m.group(1).split(",") if p.strip()]:
        if prop.lower() not in body.lower():
            fail.append(f"{card.name}: prop {prop!r} not in any beat")

for line in INV.read_text().splitlines():
    m = re.match(r"^\s*ch(\d+)\s", line)
    if m and int(m.group(1)) not in chapters:
        fail.append(f"inventory: ch{m.group(1)} not in chapter map")

if fail:
    print("FAIL"); [print(" ", f) for f in fail]; sys.exit(1)
print(f"OK {len(list(CARDS.glob('*.md')))} cards, {len(chapters)} chapters")