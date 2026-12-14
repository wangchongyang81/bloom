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

DIRS = (ROOT, BIBLE, CAST, VOICE, CARDS)

def locate(name):
    for d in DIRS:
        p = d / name
        if p.is_file():
            return p
    raise SystemExit(f"FAIL: cannot locate {name}")

def md_files():
    out = [FACTS]
    for d in (BIBLE, CAST, VOICE, CARDS):
        out += sorted(d.glob("*.md"))
    return out

def cast_files():
    return sorted(CAST.glob("*.md"))