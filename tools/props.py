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

SYN = {
    "EMITTER": ["emitter"], "HAMMER": ["hammer"],
    "FIRE AXE": ["fire axe", "axe"], "COIN": ["coin"],
    "RING BAND": ["ring band"], "SATCHEL": ["satchel"],
    "SATCOM LAPTOP": ["satcom"], "PHONE": ["phone"],
}

for card in cards:
    text = card.read_text()
    m = re.search(r"^props:[ \t]*(.*)$", text, re.M)
    if not m:
        fail.append(f"{card.name}: no props field")
        continue
    body = norm(text[:m.start()]).lower()
    for prop in [p.strip() for p in m.group(1).split(",") if p.strip()]:
        if norm(prop).lower() not in body:
            fail.append(f"{card.name}: prop {prop!r} not in any beat")

heading = None
for line in (BIBLE / "inventory.md").read_text().splitlines():
    h = re.match(r"^## (.+?)(?: $$|$)", line)
    if h:
        heading = SYN.get(h.group(1).strip())
        continue
    m = re.match(r"^\s*ch(\d+)(?:-(\d+))?\s", line)
    if not (m and heading):
        continue
    lo = int(m.group(1))
    hi = int(m.group(2) or lo)
    for ch in range(lo, hi + 1):
        if ch not in chapters:
            fail.append(f"inventory: ch{ch} not in chapter map")
            continue
        card = CARDS / f"{ch:03d}.md"
        if not card.exists():
            fail.append(f"inventory: ch{ch} has no card")
            continue
        if not any(t in norm(card.read_text()).lower() for t in heading):
            fail.append(f"{card.name}: inventory custody {heading[0]!r} not in beats")

if fail:
    print(f"FAIL {len(fail)}")
    [print(" ", f) for f in fail]
    sys.exit(1)
print(f"OK {len(cards)} cards, {len(chapters)} chapters")