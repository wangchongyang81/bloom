#!/usr/bin/env python3
import hashlib, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "state" / "manifest.sha256"
BURNDOWN = ROOT / "state" / "burndown.json"
STATUSES = {"open", "ruled", "closed", "blocked", "wontfix"}

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    if not MANIFEST.exists():
        print("FAIL: no manifest"); return 1
    bad = []
    for line in MANIFEST.read_text().splitlines():
        if not line.strip(): continue
        h, rel = line.split("  ", 1)
        p = ROOT / rel
        if not p.exists(): bad.append(f"MISSING {rel}"); continue
        if sha(p) != h: bad.append(f"CHANGED {rel}")
    if bad:
        print("FAIL"); [print(" ", b) for b in bad]; return 1
    bd = json.loads(BURNDOWN.read_text())
    ids = set()
    for it in bd["items"]:
        for k in ("id", "class", "status", "title", "files", "depends_on", "closed_by"):
            if k not in it: print(f"FAIL schema {it.get('id')} missing {k}"); return 1
        if it["id"] in ids: print(f"FAIL duplicate {it['id']}"); return 1
        ids.add(it["id"])
        if it["status"] not in STATUSES: print(f"FAIL status {it['id']}"); return 1
    print(f"OK {len(ids)} items, {len(MANIFEST.read_text().splitlines())} files hashed")
    return 0

sys.exit(main())