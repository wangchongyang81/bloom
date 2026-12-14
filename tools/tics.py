#!/usr/bin/env python3
"""tics.py - enforce character tells and forbidden phrases.

Reads cast/*.md. In each file:

  "## verbal tells (max N, used sparingly)"  -> registered tells.
      Quoted strings are the checkable part. A tell is allowed once
      per chapter unless the item says otherwise ("twice per
      scene", "ch36 only"). No chapter may use more than N distinct
      tells for one character.
  "## six forbidden tics"                    -> banned phrases.
      Only items carrying a quoted string are checked. Items giving
      "chN" are allowed in those chapters.

  python tools/tics.py check             all cards and volumes
  python tools/tics.py check cards/ch-020.md
  python tools/tics.py report            coverage per character
  python tools/tics.py list NAME         one character's entries

Exit 0 clean, 1 on any error, 2 on usage.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAST = ROOT / "cast"
SCAN_DIRS = ("cards", "volumes")

WORDNUM = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5}

TELL_BUDGET = {"twice per scene": 2, "once per scene": 1,
               "three per chapter": 3}

class Usage(SystemExit):
    pass

# ---------------------------------------------------------------- parse

def canonical_from(path):
    first = path.read_text(encoding="utf-8").splitlines()[0]
    name = first.lstrip("# ").split("\u2014")[0]
    return [p.strip() for p in name.split("/") if p.strip()]

def section(text, head_pat):
    m = re.search(head_pat, text, re.I | re.M)
    if not m:
        return None, None
    start = m.end()
    nxt = re.search(r"^##\s", text[start:], re.M)
    body = text[start:start + nxt.start()] if nxt else text[start:]
    return m.group(0), body

def items(body):
    out = []
    for line in body.splitlines():
        m = re.match(r"^\s*\d+\.\s+(.*)$", line)
        if not m:
            continue
        raw = m.group(1).strip()
        out.append({"raw": raw,
                    "quoted": [q.strip() for q in re.findall(r'"([^"]+)"', raw)],
                    "chapters": sorted({int(x) for x in
                                        re.findall(r"ch(\d+)", raw)}),
                    "budget": next((v for k, v in TELL_BUDGET.items()
                                    if k in raw.lower()), 1)})
    return out

def load():
    if not CAST.is_dir():
        raise Usage(f"missing {CAST.relative_to(ROOT)}")
    chars = {}
    for f in sorted(CAST.glob("*.md")):
        text = f.read_text(encoding="utf-8")
        names = canonical_from(f)
        head, body = section(text, r"^##\s+verbal tells[^\n]*")
        cap = 3
        if head:
            m = re.search(r"max\s+(\w+)", head, re.I)
            if m:
                cap = WORDNUM.get(m.group(1).lower(), 3)
        tells = items(body) if body else []
        _, fbody = section(text, r"^##\s+six forbidden tics[^\n]*")
        forbidden = items(fbody) if fbody else []
        chars[f.stem] = {"names": names, "cap": cap, "tells": tells,
                         "forbidden": forbidden}
    return chars

# ---------------------------------------------------------------- scan

def chapter_files(args):
    if args:
        return [Path(a).resolve() for a in args if Path(a).suffix == ".md"]
    out = []
    for d in SCAN_DIRS:
        p = ROOT / d
        if p.is_dir():
            out.extend(sorted(p.rglob("ch-*.md")))
    return out

def chapter_no(path):
    m = re.search(r"ch-(\d+)\S*\.md$", path.name)
    return int(m.group(1)) if m else None

def paragraphs(text):
    return [(i, p) for i, p in enumerate(re.split(r"\n\s*\n", text)) if p.strip()]

def speaks(name, para):
    return re.search(rf"\b{re.escape(name)}\b", para) is not None

def check_file(path, chars, errs, warns):
    ch = chapter_no(path)
    if ch is None:
        return
    rel = path.relative_to(ROOT)
    body = re.sub(r"\A---.*?\n---\n", "",
                  path.read_text(encoding="utf-8"), flags=re.S)

    for key, meta in chars.items():
        name = meta["names"][0]

        hits = {}
        for tell in meta["tells"]:
            for q in tell["quoted"]:
                if tell["chapters"] and ch not in tell["chapters"]:
                    continue
                pat = re.compile(rf"(?<!\bCheng )(?<!\bYi ){re.escape(q)}")
                for idx, para in paragraphs(body):
                    if pat.search(para) and speaks(name, para):
                        hits[q] = hits.get(q, 0) + 1
        for q, n in hits.items():
            cap = next((t["budget"] for t in meta["tells"] if q in t["quoted"]), 1)
            if n > cap:
                errs.append(f"{rel}: {name} tell {q!r} x{n}, budget {cap}")
        if len(hits) > meta["cap"]:
            errs.append(f"{rel}: {name} used {len(hits)} different tells, "
                        f"cap {meta['cap']}")

        for tic in meta["forbidden"]:
            if tic["chapters"] and ch in tic["chapters"]:
                continue
            for q in tic["quoted"]:
                pat = re.compile(rf"(?<!\bCheng )(?<!\bYi ){re.escape(q)}")
                for idx, para in paragraphs(body):
                    if pat.search(para) and speaks(name, para):
                        errs.append(f"{rel}: {name} forbidden {q!r} "
                                    f"(para {idx})")

def checkable(meta):
    return sum(len(t["quoted"]) for t in meta["tells"]), \
           sum(len(t["quoted"]) for t in meta["forbidden"])

# ---------------------------------------------------------------- main

def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, args = argv[0], argv[1:]
    chars = load()

    if cmd == "list":
        key = (args[0] if args else "").removesuffix(".md")
        if key not in chars:
            print(f"unknown character {key!r}; have: {', '.join(chars)}")
            return 2
        meta = chars[key]
        print(f"{meta['names'][0]} - cap {meta['cap']}")
        for t in meta["tells"]:
            print(f"  tell     budget {t['budget']}  {t['raw'][:80]}")
        for t in meta["forbidden"]:
            print(f"  forbid   {t['raw'][:80]}")
        return 0

    if cmd == "report":
        for key, meta in chars.items():
            t, f = checkable(meta)
            print(f"{meta['names'][0]:<14} tells {len(meta['tells'])} "
                  f"({t} checkable)  forbidden {len(meta['forbidden'])} "
                  f"({f} checkable)")
        print("\nUncheckable items:")
        for key, meta in chars.items():
            for t in meta["tells"] + meta["forbidden"]:
                if not t["quoted"]:
                    print(f"  {meta['names'][0]:<12} {t['raw'][:70]}")
        return 0

    if cmd != "check":
        print(f"unknown command {cmd!r}")
        return 2

    files = chapter_files(args)
    if not files:
        print("no chapter files found")
        return 0

    errs, warns = [], []
    for f in files:
        check_file(f, chars, errs, warns)

    for w in warns:
        print(f"warn  {w}")
    for e in errs:
        print(f"ERROR {e}")
    print(f"\n{len(files)} files  {len(errs)} errors")
    return 1 if errs else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))