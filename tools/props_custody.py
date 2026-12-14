#!/usr/bin/env python3
import re
from paths import BIBLE, CARDS, norm

KEYS = [
    ("EMITTER", ["emitter"]),
    ("HAMMER", ["hammer"]),
    ("FIRE AXE", ["fire axe"]),
    ("COIN", ["coin"]),
    ("RING BAND", ["ring band"]),
    ("SATCHEL", ["satchel"]),
    ("SATCOM", ["satcom"]),
    ("PHONE", ["phone"]),
]

def flat(s):
    return norm(s).lower().replace("-", " ")

def load():
    out = {}
    heading = None
    for line in (BIBLE / "inventory.md").read_text().splitlines():
        if line.startswith("## "):
            up = line[3:].upper()
            heading = next((syn for key, syn in KEYS if key in up), None)
            continue
        if not heading:
            continue
        for m in re.finditer(r"ch(\d+)(?:\s*-\s*(\d+))?", line):
            lo = int(m.group(1))
            hi = int(m.group(2)) if m.group(2) else lo
            for ch in range(lo, hi + 1):
                out.setdefault(ch, set()).update(heading)
    return out

if __name__ == "__main__":
    chapters = set()
    for line in (BIBLE / "chapter-map.md").read_text().splitlines():
        m = re.match(r"^(\d+)\s", line)
        if m:
            chapters.add(int(m.group(1)))
    bad, missing = [], []
    for ch, props in sorted(load().items()):
        if ch not in chapters:
            bad.append(f"inventory: ch{ch} not in chapter map")
            continue
        card = CARDS / f"{ch:03d}.md"
        if not card.exists():
            missing.append(ch)
            continue
        body = flat(card.read_text())
        present = {p for p in props if p in body}
        for p in sorted(props - present):
            if any(p in q for q in present):
                continue
            bad.append(f"{card.name}: custody {p!r} not in beats")
    if missing:
        print(f"NOTE no card: {', '.join(f'ch{m}' for m in missing)} (R-022)")
    print(f"ADVISORY {len(bad)} custody gaps")
    for b in bad:
        print(" ", b)
