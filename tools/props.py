cd /workspaces/bloom
cat > tools/props.py <<'PY'
#!/usr/bin/env python3
import re, sys
from paths import BIBLE, CARDS, norm

SYN = {
    "EMITTER": ["emitter"], "HAMMER": ["hammer"],
    "FIRE AXE": ["fire axe", "axe"], "COIN": ["coin"],
    "RING BAND": ["ring band"], "SATCHEL": ["satchel"],
    "SATCOM LAPTOP": ["satcom"], "PHONE": ["phone"],
}

def custody():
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
    m = re.search(r"^props:[ \t]*(.*)$", text, re.M)
    if not m:
        fail.append(f"{card.name}: no props field")
        continue
    body = norm(text[:m.start()]).lower()
    for prop in [p.strip() for p in m.group(1).split(",") if p.strip()]:
        if norm(prop).lower() not in body:
            fail.append(f"{card.name}: prop {prop!r} not in any beat")

for ch, props in sorted(custody().items()):
    if ch not in chapters:
        fail.append(f"inventory: ch{ch} not in chapter map")
        continue
    card = CARDS / f"{ch:03d}.md"
    if not card.exists():
        fail.append(f"inventory: ch{ch} has no card")
        continue
    body = norm(card.read_text()).lower()
    for prop in sorted(props):
        if prop not in body:
            fail.append(f"{card.name}: custody {prop!r} not in beats")

if fail:
    print(f"FAIL {len(fail)}")
    for f in fail:
        print(" ", f)
    sys.exit(1)
print(f"OK {len(cards)} cards, {len(chapters)} chapters")
PY