import re
from paths import BIBLE

SYN = {
    "EMITTER": ["emitter"], "HAMMER": ["hammer"],
    "FIRE AXE": ["fire axe", "axe"], "COIN": ["coin"],
    "RING BAND": ["ring band"], "SATCHEL": ["satchel"],
    "SATCOM LAPTOP": ["satcom"], "PHONE": ["phone"],
}

def load():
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
    return custody

if __name__ == "__main__":
    c = load()
    print(f"custody chapters: {len(c)}")
    for ch in sorted(c):
        print(f"  {ch:03d}: {sorted(c[ch])}")