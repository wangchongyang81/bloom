#!/usr/bin/env python3
"""wc.py - count and budget-check chapter prose.

Prose files carry block markers on their own line:

    [SEX]   explicit scene
    [DLG]   dialogue block
    [DESC]  description

Text before the first marker is counted as DESC. Targets come from
the matching card's front matter (wc, sex, dlg, desc) in
cards/ch-NNN.md. check compares each block against its target inside
a tolerance and fails if a block is over, if the chapter total
drifts, or if the sex ratio leaves the 6-40% band.

  python tools/wc.py count volumes/v01/ch-016.md
  python tools/wc.py check
  python tools/wc.py check volumes/v01/ch-016.md --tol 8
  python tools/wc.py summary

Exit 0 clean, 1 on any error, 2 on usage.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CARDS = ROOT / "cards"
PROSE = ROOT / "volumes"

MARK = re.compile(r"^\s*\x5b(SEX|DLG|DESC)\x5d\s*$", re.M)
BLOCKS = ("sex", "dlg", "desc")
FLOOR, CEIL = 0.06, 0.40
GLOBAL = (0.29, 0.31)
DEFAULT_TOL = 5.0

class Usage(SystemExit):
    pass

# ---------------------------------------------------------------- read

def strip_front(text):
    return re.sub(r"\A---\r?\n.*?\r?\n---\r?\n", "", text, flags=re.S)

def card_targets(ch):
    p = CARDS / f"ch-{ch:03d}.md"
    if not p.exists():
        raise Usage(f"missing card {p.relative_to(ROOT)}")
    body = re.search(r"\A---\r?\n(.*?)\r?\n---", p.read_text(encoding="utf-8"), re.S)
    if not body:
        raise Usage(f"card {p.relative_to(ROOT)} has no front matter")
    got = {}
    for line in body.group(1).splitlines():
        m = re.match(r"^(\w+):\s*(\d+)\s*$", line)
        if m:
            got[m.group(1)] = int(m.group(2))
    missing = [k for k in ("wc", "sex", "dlg", "desc") if k not in got]
    if missing:
        raise Usage(f"card ch-{ch:03d} missing {', '.join(missing)}")
    return got

def blocks(path):
    text = strip_front(path.read_text(encoding="utf-8"))
    out, cur = {b: "" for b in BLOCKS}, "desc"
    for line in text.splitlines():
        m = MARK.match(line)
        if m:
            cur = m.group(1).lower()
            continue
        out[cur] += line + "\n"
    return {b: len(re.findall(r"\S+", t)) for b, t in out.items()}

def chapter_no(path):
    m = re.search(r"ch-(\d{3})\.md$", path.name)
    return int(m.group(1)) if m else None

def targets_for(path):
    ch = chapter_no(path)
    if ch is None:
        raise Usage(f"{path.name} is not ch-NNN.md")
    return ch, card_targets(ch)

def prose_files(args):
    if args:
        return [Path(a).resolve() for a in args if Path(a).suffix == ".md"]
    out = []
    for p in sorted(PROSE.rglob("ch-*.md")):
        if chapter_no(p) is not None:
            out.append(p)
    return out

def fmt(got, want):
    return "  ".join(f"{b} {got[b]:>5}/{want[b]:<5}" for b in BLOCKS)

# ---------------------------------------------------------------- checks

def check_one(path, tol, errs, warns):
    ch, want = targets_for(path)
    rel = path.relative_to(ROOT)
    got = blocks(path)

    for b in BLOCKS:
        hi, lo = want[b] * (1 + tol / 100), want[b] * (1 - tol / 100)
        if got[b] > hi:
            errs.append(f"{rel}: {b} {got[b]} over {want[b]} by {tol:.0f}%")
        elif got[b] < lo:
            warns.append(f"{rel}: {b} {got[b]} under {want[b]} by {tol:.0f}%")

    total, tgt = sum(got.values()), want["wc"]
    if abs(total - tgt) > tgt * tol / 100:
        errs.append(f"{rel}: total {total} against {tgt} by {tol:.0f}%")

    if total:
        ratio = got["sex"] / total
        if not FLOOR < ratio < CEIL:
            errs.append(f"{rel}: sex ratio {ratio:.2%} outside "
                        f"{FLOOR:.0%}-{CEIL:.0%}")

def summary(files):
    rows, tot = [], dict.fromkeys(BLOCKS, 0)
    for p in files:
        ch, _ = targets_for(p)
        got = blocks(p)
        for b in BLOCKS:
            tot[b] += got[b]
        n = sum(got.values())
        rows.append((ch, got, n, n and got["sex"] / n))

    for ch, got, n, ratio in sorted(rows):
        flag = "" if ratio and FLOOR < ratio < CEIL else "!"
        print(f"ch{ch:03d}  {n:>5}  {ratio:>6.1%} {flag}")

    grand = sum(tot.values())
    print(f"\ntotal {grand}  " + fmt(tot, tot))
    if not grand:
        return 0
    ratio = tot["sex"] / grand
    ok = GLOBAL[0] <= ratio <= GLOBAL[1]
    print(f"sex {ratio:.2%}  target {GLOBAL[0]:.0%}-{GLOBAL[1]:.0%}  "
          f"{'ok' if ok else 'FAIL'}")
    if any(r and not FLOOR < r < CEIL for _, _, _, r in rows):
        print("chapters outside band marked !")
        return 1
    return 0 if ok else 1

# ---------------------------------------------------------------- main

def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, rest, tol = argv[0], [], DEFAULT_TOL
    it = iter(argv[1:])
    for a in it:
        if a == "--tol":
            val = next(it, None)
            if val is None or not val.replace(".", "").isdigit():
                print("--tol needs a number")
                return 2
            tol = float(val)
        else:
            rest.append(a)

    files = prose_files(rest)
    if not files:
        print("no prose files found")
        return 0

    if cmd == "count":
        for p in files:
            got = blocks(p)
            print(f"{p.relative_to(ROOT)}  {fmt(got, dict.fromkeys(BLOCKS, 0))}")
        return 0

    if cmd == "summary":
        return summary(files)

    if cmd != "check":
        print(f"unknown command {cmd!r}")
        return 2

    errs, warns = [], []
    for p in files:
        check_one(p, tol, errs, warns)
    for w in warns:
        print(f"warn  {w}")
    for e in errs:
        print(f"ERROR {e}")
    print(f"\n{len(files)} files  {len(errs)} errors  {len(warns)} warnings  "
          f"tol {tol:.0f}%")
    return 1 if errs else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))