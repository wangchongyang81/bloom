#!/usr/bin/env python3
import re
from pathlib import Path
from paths import BIBLE, CARDS

figs = {}
for line in (BIBLE / "chapter-map.md").read_text().splitlines():
    m = re.match(r"^(\d+)\s", line)
    if not m:
        continue
    tail = line.split()[-4:]
    if len(tail) == 4 and all(x.isdigit() for x in tail):
        figs[int(m.group(1))] = tail[:3]

n = 0
for card in sorted(CARDS.glob("*.md")):
    ch = int(card.stem)
    if ch not in figs:
        print(f"{card.name}: no map row"); continue
    wc, sex, dlg = figs[ch]
    t = card.read_text()
    t2, k = re.subn(r"^wc:\s*\d+\s+sex:\s*\d+\s+dlg:\s*\d+$",
                    f"wc: {wc} sex: {sex} dlg: {dlg}", t, count=1, flags=re.M)
    if k:
        card.write_text(t2); n += 1
print(f"synced {n} cards to map")
