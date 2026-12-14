#!/usr/bin/env python3
import re
from paths import BIBLE, CARDS, norm

SYN = {
    "EMITTER": ["emitter"], "HAMMER": ["hammer"],
    "FIRE AXE": ["fire axe", "axe"], "COIN": ["coin"],
    "RING BAND": ["ring band"], "SATCHEL": ["satchel"],
    "SATCOM LAPTOP": ["satcom"], "PHONE": ["phone"],
}

custody = {}
heading = None
for line in (BIBLE / "inventory.md").read_text().splitlines():
    h = re.match(r"^## (.+?)(?: $$|$)", line)
    if h:
        heading = SYN.get(h.group(1).strip())
        continue
    m = re.match(r"^\s*ch(\d+)(?:-(\d+))?\s", line)
    if m and heading:
        lo = int(m.group(1))
        hi = int(m.group(2) or lo)
        for ch in range(lo, hi + 1):
            custody.setdefault(ch, set()).update(heading)
print(f"custody chapters: {len(custody)}")

trimmed = 0
for card in sorted(CARDS.glob("*.md")):
    ch = int(card.stem)
    text = card.read_text()
    m = re.search(r"^props:[ \t]*(.*)$", text, re.M)
    if not m:
        continue
    body = norm(text[:m.start()]).lower()
    keep, drop = [], []
    for p in [x.strip() for x in m.group(1).split(",") if x.strip()]:
        low = norm(p).lower()
        if low in body:
            keep.append(p)
        elif any(t in low for t in custody.get(ch, set())):
            keep.append(p)
        else:
            drop.append(p)
    if drop:
        new = "props: " + ", ".join(keep) if keep else "props:"
        card.write_text(text[:m.start()] + new + text[m.end():])
        trimmed += len(drop)
        print(f"{card.name}: trimmed {drop}")
print(f"trimmed {trimmed}")