cat > tools/readd_custody.py <<'PY'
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
    h = re.match(r"^##\s+(.+?)(?:\s+$$|$)", line)
    if h:
        heading = SYN.get(h.group(1).strip())
        continue
    m = re.match(r"^\s*ch(\d+)(?:\s*-\s*(\d+))?", line)
    if m and heading:
        lo = int(m.group(1))
        hi = int(m.group(2) or lo)
        for ch in range(lo, hi + 1):
            custody.setdefault(ch, set()).update(heading)

print(f"custody chapters: {len(custody)}")
for ch in sorted(custody):
    print(f"  {ch:03d}: {sorted(custody[ch])}")

added = 0
for ch, props in sorted(custody.items()):
    card = CARDS / f"{ch:03d}.md"
    if not card.exists():
        continue
    text = card.read_text()
    m = re.search(r"^props:[ \t]*(.*)$", text, re.M)
    if not m:
        continue
    cur = [p.strip() for p in m.group(1).split(",") if p.strip()]
    low = {norm(p).lower() for p in cur}
    new = sorted(p for p in props if p not in low)
    if new:
        card.write_text(text[:m.start()] + "props: " + ", ".join(cur + new) + text[m.end():])
        added += len(new)
        print(f"{card.name}: +{new}")
print(f"added {added}")
PY