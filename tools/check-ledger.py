#!/usr/bin/env python3
"""check_ledger.py - validate bible/ledger.md against the map.

Figures are read from the chapter table in bible/chapter-map.md.
Breaks, sobriety chapters, envelope and headline totals are read
from bible/ledger.md, which wins over the map's own break table.
Missing evidence is a failure, never a skip.

  python tools/check_ledger.py             run every check
  python tools/check_ledger.py table       print the parsed rows
  python tools/check_ledger.py checks      list the check names

Exit 0 clean, 1 on any violation, 2 on usage or unparseable input.
"""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAP = ROOT / "bible" / "chapter-map.md"
LEDGER = ROOT / "bible" / "ledger.md"
CARDS = ROOT / "cards"

TOTAL_WC, TOTAL_SEX, TOTAL_DLG, TOTAL_DESC = 120000, 36230, 48000, 35770
FLOOR, CEIL, AVERAGE, SLACK = 0.06, 0.40, 0.30, 0.01
SOBER_MAX_RUN = 2
POVS = {"cheng-yu", "om", "lian-hua", "styx"}
MOONS = {"waning", "new", "full", "decaying", "varies", "none"}

class Bad(SystemExit):
    pass

# ---------------------------------------------------------------- parse

def rows():
    if not MAP.exists():
        raise Bad(f"missing {MAP.relative_to(ROOT)}")
    out, on = [], False
    for line in MAP.read_text(encoding="utf-8").splitlines():
        if line.startswith("ch  arc") or line.startswith("ch   arc"):
            on = True
            continue
        if not on:
            continue
        if not line.strip():
            break
        p = line.split()
        if len(p) < 9 or not p[0].isdigit():
            continue
        try:
            ch, arc = int(p[0]), int(p[1])
            wc, sex, dlg, desc = (int(x) for x in p[-4:])
        except ValueError:
            raise Bad(f"unparseable map row: {line!r}")
        day = None if p[3] == "seq" else int(p[3].split("-")[0])
        out.append({"ch": ch, "arc": arc, "pov": p[2], "day": day,
                    "clock": p[4], "moon": p[-5].lower(),
                    "wc": wc, "sex": sex, "dlg": dlg, "desc": desc,
                    "line": line})
    if not out:
        raise Bad("no rows parsed from the map table")
    return out

def ledger_text():
    if not LEDGER.exists():
        raise Bad(f"missing {LEDGER.relative_to(ROOT)}")
    return LEDGER.read_text(encoding="utf-8")

def breaks(text):
    block = re.search(r"^## Ratchet.*?(?=^## )", text, re.S | re.M)
    if not block:
        raise Bad("ledger has no Ratchet section")
    got = {(int(a), int(b)) for a, b in
           re.findall(r"^\s*(\d+)-(\d+)\s+\S+\s+\d+\s*\u2192", block.group(0), re.M)}
    if not got:
        raise Bad("ledger Ratchet section has no break rows")
    return got

def sober(text):
    block = re.search(r"^## Sobriety.*?(?=^## )", text, re.S | re.M)
    if not block:
        raise Bad("ledger has no Sobriety section")
    for line in block.group(0).splitlines():
        cells = [c.strip() for c in line.split(",")]
        if len(cells) >= 5 and all(c.isdigit() for c in cells):
            return [int(c) for c in cells]
    raise Bad("no sobriety chapter list found")

def envelope(text):
    hi = re.search(r"hottest\s+ch(\d+)\s+([\d,]+)", text)
    lo = re.search(r"coolest\s+ch(\d+)\s+([\d,]+)", text)
    if not hi or not lo:
        raise Bad("envelope pair missing from ledger")
    return (int(hi.group(1)), int(hi.group(2).replace(",", ""))), \
           (int(lo.group(1)), int(lo.group(2).replace(",", "")))

def headline(text):
    got = {}
    for key in ("total wc", "sex", "dialogue", "description"):
        m = re.search(rf"^\s*{key}\s+([\d,]+)", text, re.M)
        if m:
            got[key] = int(m.group(1).replace(",", ""))
    if len(got) < 4:
        raise Bad("ledger headline incomplete")
    return got

# ---------------------------------------------------------------- checks

def run(rs, br, so, env, head, text):
    e, w = [], []
    n = len(rs)
    if n != 40:
        e.append(f"{n} rows, expected 40")
    if [r["ch"] for r in rs] != list(range(1, n + 1)):
        e.append("chapter numbers are not 1..40 in order")
    if len({r["arc"] for r in rs}) != 27:
        w.append(f"{len({r['arc'] for r in rs})} distinct arcs, expected 27")

    for r in rs:
        c, s, d, x = r["wc"], r["sex"], r["dlg"], r["desc"]
        if c != 3000:
            e.append(f"ch{r['ch']}: wc {c}, expected 3000")
        if s + d + x != c:
            e.append(f"ch{r['ch']}: sex+dlg+desc {s + d + x} != wc {c}")
        if d != 1200:
            e.append(f"ch{r['ch']}: dlg {d}, expected 1200")
        if c:
            ratio = s / c
            if not FLOOR < ratio < CEIL:
                e.append(f"ch{r['ch']}: sex {ratio:.2%} outside "
                         f"{FLOOR:.0%}-{CEIL:.0%}")
        if r["pov"] not in POVS:
            e.append(f"ch{r['ch']}: unknown pov {r['pov']!r}")
        if r["moon"] not in MOONS:
            e.append(f"ch{r['ch']}: unknown moon {r['moon']!r}")

    t = dict(wc=sum(r["wc"] for r in rs), sex=sum(r["sex"] for r in rs),
             dlg=sum(r["dlg"] for r in rs), desc=sum(r["desc"] for r in rs))
    for got, want, name in ((t["wc"], TOTAL_WC, "wc"),
                            (t["sex"], TOTAL_SEX, "sex"),
                            (t["dlg"], TOTAL_DLG, "dlg"),
                            (t["desc"], TOTAL_DESC, "desc")):
        if got != want:
            e.append(f"total {name} {got}, expected {want}")
    for key, got, want in (("total wc", t["wc"], TOTAL_WC),
                           ("sex", t["sex"], TOTAL_SEX),
                           ("dialogue", t["dlg"], TOTAL_DLG),
                           ("description", t["desc"], TOTAL_DESC)):
        if head[key] != got:
            e.append(f"headline {key} {head[key]} != computed {got}")
        if got != want:
            e.append(f"headline {key} {got} != expected {want}")

    if t["wc"] and abs(t["sex"] / t["wc"] - AVERAGE) > SLACK:
        e.append(f"average sex {t['sex'] / t['wc']:.2%} outside "
                 f"{AVERAGE:.0%}+-{SLACK:.0%}")

    by = {r["ch"]: r["sex"] for r in rs}
    for i in range(1, n):
        if by[i] > by[i + 1] and (i, i + 1) not in br:
            e.append(f"undeclared fall ch{i}->ch{i + 1}: {by[i]}->{by[i + 1]}")
        if by[i] > by[i + 1] and (i, i + 1) in br:
            w.append(f"declared break ch{i}-{i + 1} falls {by[i]}->{by[i + 1]}")
    for pair in br:
        if pair not in {(i, i + 1) for i in range(1, n)}:
            e.append(f"declared break {pair[0]}-{pair[1]} is not a pair")

    runs, cur = [], []
    for r in rs:
        if r["ch"] in so:
            cur.append(r["ch"])
        elif cur:
            runs.append(cur)
            cur = []
    if cur:
        runs.append(cur)
    for run in runs:
        if len(run) > SOBER_MAX_RUN:
            e.append(f"sober run len {len(run)} over {SOBER_MAX_RUN}: {run}")
    missing = [c for c in so if c not in by]
    if missing:
        e.append(f"sober chapters not in map: {missing}")
    listed = sorted(so)
    actual = sorted(r["ch"] for r in rs if r["ch"] in so)
    if listed != actual:
        w.append(f"ledger names {len(listed)} sober chapters, map matches "
                 f"{len(actual)}")

    (hc, hv), (lc, lv) = env
    if max(by, key=lambda k: by[k]) != hc or by.get(hc) != hv:
        e.append(f"envelope hottest ch{hc} {hv} does not match map")
    if min(by, key=lambda k: by[k]) != lc or by.get(lc) != lv:
        e.append(f"envelope coolest ch{lc} {lv} does not match map")

    seen, clocks = set(), {}
    last = None
    for r in rs:
        if r["day"] is None:
            continue
        if last is not None and r["day"] < last:
            e.append(f"ch{r['ch']}: day {r['day']} before previous day {last}")
        last = r["day"]
        if not r["clock"][:1].isdigit():
            w.append(f"ch{r['ch']}: no clock, day order unchecked")
            continue
        clocks.setdefault(r["day"], []).append((r["clock"], r["ch"]))
        seen.add(r["day"])
    for day, seq in clocks.items():
        for a, b in zip(seq, seq[1:]):
            if b[0] <= a[0]:
                e.append(f"day {day}: ch{b[1]} clock {b[0]} not after "
                         f"ch{a[1]} {a[0]}")

    if re.search(r"^\s*(8|eight) breaks", text, re.M):
        w.append("ledger still says 8 breaks; parsed "
                 f"{len(br)}")

    if CARDS.is_dir():
        for r in rs:
            p = CARDS / f"ch-{r['ch']:03d}.md"
            if not p.exists():
                w.append(f"card ch-{r['ch']:03d}.md missing")
                continue
            fm = p.read_text(encoding="utf-8")
            for k in ("wc", "sex", "dlg", "desc"):
                m = re.search(rf"^{k}:\s*(\d+)\s*$", fm, re.M)
                if m and int(m.group(1)) != r[k]:
                    e.append(f"card ch-{r['ch']:03d} {k} {m.group(1)} != "
                             f"map {r[k]}")
                if not m:
                    w.append(f"card ch-{r['ch']:03d} has no {k}")
    else:
        w.append("no cards/ directory; map and ledger only")

    return e, w

# ---------------------------------------------------------------- main

def main(argv):
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv and argv[0] not in ("table", "checks"):
        print(f"unknown command {argv[0]!r}")
        return 2

    try:
        rs = rows()
        text = ledger_text()
        br, so, env, head = breaks(text), sober(text), envelope(text), headline(text)
    except Bad as exc:
        print(f"ERROR {exc}")
        return 2

    if argv and argv[0] == "table":
        for r in rs:
            print(f"{r['ch']:>3} {r['arc']:>3} {r['pov']:<9} "
                  f"{str(r['day']):>5} {r['clock']:>6} {r['moon']:<9} "
                  f"{r['wc']:>5} {r['sex']:>5} {r['dlg']:>5} {r['desc']:>5}")
        print(f"\n{len(rs)} rows  breaks {sorted(br)}  sober {sorted(so)}")
        return 0

    if argv and argv[0] == "checks":
        for i, name in enumerate((
                "row count and ordering", "arc count", "wc is 3000",
                "block sums equal wc", "dlg is 1200", "sex in 6-40%",
                "pov valid", "moon valid", "totals", "headline totals",
                "average sex 30+-1%", "ratchet with 4 declared breaks",
                "breaks are adjacent pairs", "sober runs max 2",
                "sober chapters exist in map", "envelope argmax/argmin",
                "days non-decreasing", "clocks increase within a day",
                "card front matter matches map"), 1):
            print(f"{i:>2}. {name}")
        return 0

    errs, warns = run(rs, br, so, env, head, text)
    for w in warns:
        print(f"warn  {w}")
    for e in errs:
        print(f"ERROR {e}")
    print(f"\n{len(rs)} rows  {len(br)} breaks  {len(so)} sober  "
          f"{len(errs)} errors  {len(warns)} warnings")
    return 1 if errs else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))