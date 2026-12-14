#!/usr/bin/env python3
"""names.py - enforce bible/names.md across the manuscript.

Authoritative data (canonical forms, CJK, short forms, first-use
columns, forbidden strings) is read from bible/names.md. The rules
about WHO may use a short form live in SHORT_FORMS below and refer
to that data.

  python tools/names.py check            scan cards/ and volumes/
  python tools/names.py check cards/ch-016.md
  python tools/names.py list             print the parsed table
  python tools/names.py find RAN         show every hit with context

Exit 0 clean, 1 on any error, 2 on usage.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAMES = ROOT / "bible" / "names.md"
SCAN_DIRS = ("cards", "volumes")

# ---------------------------------------------------------------- data

class NamesError(SystemExit):
    pass

def load():
    if not NAMES.exists():
        raise NamesError(f"missing {NAMES.relative_to(ROOT)}")
    text = NAMES.read_text(encoding="utf-8")
    people, forbidden = {}, []
    mode = None
    for raw in text.splitlines():
        line = raw.rstrip()
        if line.startswith("## "):
            mode = line[3:].strip().lower()
            continue
        if mode == "people" and "|" in line and not line.startswith("canonical"):
            cells = [c.strip() for c in line.split("|")]
            if len(cells) < 4:
                continue
            canon, cjk, shorts, first = cells[0], cells[1], cells[2], cells[3]
            m = re.search(r"ch(\d+)", first)
            people[canon] = {
                "cjk": "" if cjk == "\u2014" else cjk,
                "shorts": [] if shorts.startswith("\u2014") else [
                    s.strip() for s in shorts.split(";") if s.strip()
                ],
                "first": int(m.group(1)) if m else None,
                "raw_shorts": shorts,
                "raw_first": first,
            }
        if mode and mode.startswith("forbidden"):
            if not line:
                mode = None
                continue
            if not line.startswith("#"):
                for tok in re.split(r"[,\s]+", line):
                    tok = tok.strip(" .")
                    if tok and tok not in ("and", "as", "a", "name"):
                        forbidden.append(tok)
    return people, forbidden

# short form -> (speaker canonical, allow window, max per chapter, note)
SHORT_FORMS = {
    "Yu":       ("Yi Ran",  (1, 900), None, "only when he is calm"),
    "Ran":      ("Cheng Yu", (1, 900), None, "only when he is calm"),
    "Big Brain":("Ah Rou",  (19, 22), None, "dies at 22"),
    "Yu-ge":    ("Jia Bao", (1, 900), None, "always"),
    "sweet":    ("Lian Hua",(1, 900), 2,    "never in front of her mother"),
    "ge":       ("Ah Rou",  (17, 900), None, "of Ah Feng only"),
    "Xing":     ("Yi Ran",  (36, 36), 1,    "once"),
}

# canonical -> earliest legal chapter (override the table where the
# table gives a two-part first-use column)
FIRST_OVERRIDE = {"STYX": 14, "Cerebus": 16, "OM": None}

OM_NAMED_FROM = 40
ALICE_PAIR = re.compile(r"\bAlice\b(?! Lin)")

# ---------------------------------------------------------------- find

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
    m = re.search(r"ch-(\d+)\.md$", path.name)
    return int(m.group(1)) if m else None

def paragraphs(text):
    return [(i, p) for i, p in enumerate(re.split(r"\n\s*\n", text))
            if p.strip()]

# ---------------------------------------------------------------- checks

def check_file(path, people, forbidden, errs, warns):
    ch = chapter_no(path)
    if ch is None:
        return
    rel = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8")
    body = re.sub(r"\A---.*?\n---\n", "", text, flags=re.S)

    for tok in forbidden:
        pat = re.compile(rf"(?<![\w-]){re.escape(tok)}(?![\w-])")
        for m in pat.finditer(body):
            ln = body.count("\n", 0, m.start()) + 1
            errs.append(f"{rel}:{ln}: forbidden {tok!r}")

    in_card = path.parent.name == "cards"
    for canon, meta in people.items():
        if in_card:
            continue
        first = FIRST_OVERRIDE.get(canon, meta["first"])
        if first is None or first <= ch:
            continue
        for m in re.finditer(rf"(?<![\w-]){re.escape(canon)}(?![\w-])", body):
            ln = body.count("\n", 0, m.start()) + 1
            errs.append(f"{rel}:{ln}: {canon} before first use ch{first}")
            break

    if ch < OM_NAMED_FROM:
        for m in re.finditer(r"(?<![\w-])OM(?![\w-])", body):
            ln = body.count("\n", 0, m.start()) + 1
            errs.append(f"{rel}:{ln}: OM named before ch{OM_NAMED_FROM}")
            break

    for m in ALICE_PAIR.finditer(body):
        ln = body.count("\n", 0, m.start()) + 1
        warns.append(f"{rel}:{ln}: bare 'Alice' (file says Alice Lin)")

    for form, (speaker, (lo, hi), cap, note) in SHORT_FORMS.items():
        if not lo <= ch <= hi:
            pat = re.compile(rf"(?<![\w-]){re.escape(form)}(?![\w-])")
            if pat.search(body):
                errs.append(
                    f"{rel}: {form!r} outside ch{lo}-{hi} ({note})")
            continue
        hits = 0
        for idx, para in paragraphs(body):
            pat = re.compile(
                rf"(?<!\bCheng )(?<!\bYi ){re.escape(form)}(?![\w-])")
            for m in pat.finditer(para):
                hits += 1
                if speaker.split()[0] not in para and speaker not in para:
                    errs.append(
                        f"{rel}: para {idx}: {form!r} with no {speaker} "
                        f"in the paragraph")
        if cap and hits > cap:
            errs.append(f"{rel}: {form!r} x{hits}, cap {cap}")

    for canon, meta in people.items():
        if meta["cjk"] and meta["cjk"] not in body:
            continue
        for m in re.finditer(re.escape(meta["cjk"]), body):
            ln = body.count("\n", 0, m.start()) + 1
            errs.append(f"{rel}:{ln}: CJK {meta['cjk']} in narrative")
            break

    for m in re.finditer(r"\b(?:Yiran|ChengYu|JiaBao|LianHua)\b", body):
        ln = body.count("\n", 0, m.start()) + 1
        errs.append(f"{rel}:{ln}: un-hyphenated {m.group(0)}")


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd, args = argv[0], argv[1:]
    people, forbidden = load()

    if cmd == "list":
        for canon, meta in sorted(people.items(), key=lambda kv: kv[1]["first"] or 999):
            print(f"ch{meta['first']:>4}  {canon:<14} {meta['raw_shorts']}")
        print(f"\n{len(forbidden)} forbidden strings")
        return 0

    if cmd == "find":
        if not args:
            print("usage: names.py find TOKEN")
            return 2
        pat = re.compile(rf"(?<![\w-]){re.escape(args[0])}(?![\w-])")
        files = chapter_files([])
        for f in files:
            for i, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                if pat.search(line):
                    print(f"{f.relative_to(ROOT)}:{i}: {line.strip()[:90]}")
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
        check_file(f, people, forbidden, errs, warns)

    for w in warns:
        print(f"warn  {w}")
    for e in errs:
        print(f"ERROR {e}")
    print(f"\n{len(files)} files  {len(errs)} errors  {len(warns)} warnings")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))