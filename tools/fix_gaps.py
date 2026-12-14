#!/usr/bin/env python3
import json
from pathlib import Path

def sub(path, old, new):
    p = Path(path)
    t = p.read_text()
    assert old in t, f"MISS {path}: {old[:50]!r}"
    p.write_text(t.replace(old, new, 1))
    print(f"{path}: ok")

sub("cast/mo-li.md", "work. Ten years", "work. Two years")
sub("cast/styx.md", "thirteen years between them", "eleven years between them")

r = Path("state/rulings.md")
r.write_text(r.read_text().rstrip() + """

## R-026 — A — Guo Ting's age gap
Closes I22. Guo Ting is 24 and Mo Li is 22. "Ten years older" becomes "Two years older".

## R-027 — A — STYX and Yi Ran's age gap
Closes I23. STYX is 29 and Yi Ran is 18. "thirteen years between them" becomes "eleven years between them".
""")
print("rulings.md: R-026, R-027 appended")

b = Path("state/burndown.json")
d = json.loads(b.read_text())
ids = {i["id"] for i in d["items"]}
for rid, title, files in [
    ("I22", "Guo Ting age gap wrong", ["cast/mo-li.md"]),
    ("I23", "STYX/Yi Ran age gap wrong", ["cast/styx.md"]),
]:
    if rid in ids:
        print(f"{rid} exists")
        continue
    d["items"].append({"id": rid, "class": "I", "status": "closed",
                       "title": title, "files": files,
                       "depends_on": [], "closed_by": rid.replace("I", "R-0")})
    print(f"{rid} added")
b.write_text(json.dumps(d, indent=2) + "\n")
