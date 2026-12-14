import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def _dir(name):
    p = ROOT / name
    if not p.is_dir():
        raise SystemExit(f"FAIL: no {name}/ under {ROOT}")
    return p

FACTS = ROOT / "_facts.md"
if not FACTS.is_file():
    raise SystemExit(f"FAIL: no _facts.md at {FACTS}")

BIBLE = _dir("bible")
CAST = _dir("cast")
VOICE = _dir("voice")
CARDS = _dir("cards")
VOLUMES = _dir("volumes")

DIRS = (ROOT, BIBLE, CAST, VOICE, CARDS)

def locate(name):
    for d in DIRS:
        p = d / name
        if p.is_file():
            return p
    raise SystemExit(f"FAIL: cannot locate {name}")

def md_files():
    out = [FACTS]
    for d in (BIBLE, CAST, VOICE, CARDS, VOLUMES):
        out += sorted(d.glob("*.md"))
    return out

def cast_files():
    return sorted(CAST.glob("*.md"))

def volumes_files():
    return sorted(VOLUMES.glob("*.md"))

def norm(s):
    return re.sub(r"\s+", " ", s).strip()

MISSES = []

def sub(name, old, new, required=True):
    p = locate(name)
    t = p.read_text()
    pat = re.compile(r"\s+".join(re.escape(w) for w in old.split()))
    m = pat.search(t)
    if m:
        p.write_text(t[:m.start()] + new + t[m.end():])
        return True
    if norm(new) in norm(t):
        return True
    if required:
        MISSES.append(f"{p.name}: {old[:60]!r}")
    return False

def report():
    if MISSES:
        print(f"MISS {len(MISSES)}")
        for m in MISSES:
            print(" ", m)
        raise SystemExit(1)
    print("all applied")