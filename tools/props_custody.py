#!/usr/bin/env python3
import re
from paths import BIBLE, CARDS, norm

SYN = {
    "EMITTER": ["emitter"], "HAMMER": ["hammer"],
    "FIRE AXE": ["fire axe", "axe"], "COIN": ["coin"],
    "RING BAND": ["ring band"], "SATCHEL": ["satchel"],
    "SATCOM LAPTOP": ["satcom"], "PHONE": ["phone"],
}

def load():
    out = {}
    heading = None
    for line in (BIBLE / "inventory.md").read_text().splitlines():
        h = re.match(r"^##\s+(.+?)(?:\s+$$|$)", line)
        if h:
            heading = SYN.get(h.group(1).strip())
            continue
        m = re.match(r"^\s*ch(\d+)(?:\s*-\s*(\d+))?", line)
        if m and heading:
            lo = int(m.group(1))
            hi = int(m.group(2) or lo)
            for ch in range(lo, hi + 1):
                out.setdefault(ch, set()).update(heading)
    return out

if __name__ == "__main__":
    chapters = set()
    for line in (BIBLE / "chapter-map.md").read_text().splitlines():
        m = re.match(r"^(\d+)\s", line)
        if m:
            chapters.add(int(m.group(1)))
    bad = []
    for ch, props in sorted(load().items()):
        if ch not in chapters:
            bad.append(f"inventory: ch{ch} not in chapter map")
            continue
        card = CARDS / f"{ch:03d}.md"
        if not card.exists():
            bad.append(f"inventory: ch{ch} has no card")
            continue
        body = norm(card.read_text()).lower()
        for p in sorted(props):
            if p not in body:
                bad.append(f"{card.name}: custody {p!r} not in beats")
    print(f"ADVISORY {len(bad)} custody gaps")
    for b in bad:
        print(" ", b)
