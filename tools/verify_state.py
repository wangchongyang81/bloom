#!/usr/bin/env python3
import hashlib, json, sys
from paths import ROOT, CARDS, VOLUMES, md_files

MANIFEST = ROOT / "state" / "manifest.sha256"
BURNDOWN = ROOT / "state" / "burndown.json"
STATUSES = {"open", "ruled", "closed", "blocked", "wontfix"}

def main():
    if not MANIFEST.exists():
        print("FAIL: no manifest")
        return 1
    lines = [l for l in MANIFEST.read_text().splitlines() if l.strip()]
    actual = md_files()
    if len(lines) != len(actual):
        print(f"FAIL: manifest {len(lines)} entries, tree {len(actual)} files")
        return 1
    bad = []
    for line in lines:
        h, rel = line.split("  ", 1)
        p = ROOT / rel
        if not p.exists():
            bad.append(f"MISSING {rel}")
            continue
        if hashlib.sha256(p.read_bytes()).hexdigest() != h:
            bad.append(f"CHANGED {rel}")
    for v in sorted(VOLUMES.glob("*.md")):
        if not (CARDS / v.name).exists():
            bad.append(f"ORPHAN volume {v.name} has no card")
    if bad:
        print("FAIL")
        [print(" ", b) for b in bad]
        return 1
    bd = json.loads(BURNDOWN.read_text())
    ids = set()
    for it in bd["items"]:
        for k in ("id", "class", "status", "title", "files", "depends_on", "closed_by"):
            if k not in it:
                print(f"FAIL schema {it.get('id')} missing {k}")
                return 1
        if it["id"] in ids:
            print(f"FAIL duplicate {it['id']}")
            return 1
        ids.add(it["id"])
        if it["status"] not in STATUSES:
            print(f"FAIL status {it['id']}")
            return 1
    if len(ids) < 150:
        print(f"FAIL: burndown truncated at {len(ids)}")
        return 1
    print(f"OK {len(ids)} items, {len(lines)} files, {len(list(VOLUMES.glob('*.md')))} volumes")
    return 0

sys.exit(main())