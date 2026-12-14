#!/usr/bin/env python3
import re
from paths import CARDS, norm
from props_custody import load

c = load()
print(f"custody chapters: {len(c)}")
for ch in sorted(c):
    print(f"  {ch:03d}: {sorted(c[ch])}")

added = 0
for ch, props in sorted(c.items()):
    card = CARDS / f"{ch:03d}.md"
    if not card.exists():
        continue
    text = card.read_text()
    m = re.search(r"^props:[ \t]*(.*)$", text, re.M)
    if not m:
        continue
    body = norm(text[:m.start()]).lower()
    cur = [p.strip() for p in m.group(1).split(",") if p.strip()]
    low = {norm(p).lower() for p in cur}
    new = sorted(p for p in props if p not in low and p in body)
    if new:
        card.write_text(text[:m.start()] + "props: " + ", ".join(cur + new) + text[m.end():])
        added += len(new)
        print(f"{card.name}: +{new}")
print(f"added {added}")
