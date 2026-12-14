#!/usr/bin/env python3
import json, re
from pathlib import Path

p = Path("cards/010.md")
t = p.read_text()
m = re.search(r"^props:[ \t]*(.*)$", t, re.M)
cur = [x.strip() for x in m.group(1).split(",") if x.strip()]
if "fire axe" in cur and "axe" in cur:
    cur.remove("axe")
    p.write_text(t[:m.start()] + "props: " + ", ".join(cur) + t[m.end():])
    print("010: dropped duplicate 'axe'")

b = Path("state/burndown.json")
d = json.loads(b.read_text())
fixed = 0
for it in d["items"]:
    if it["id"] == "I22" and it.get("closed_by") != "R-026":
        it["closed_by"] = "R-026"; fixed += 1
    if it["id"] == "I23" and it.get("closed_by") != "R-027":
        it["closed_by"] = "R-027"; fixed += 1
b.write_text(json.dumps(d, indent=2) + "\n")
print(f"burndown: {fixed} closed_by corrected")
