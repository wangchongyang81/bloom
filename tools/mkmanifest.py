#!/usr/bin/env python3
import hashlib, sys
from paths import ROOT, md_files, cast_files

files = md_files()
if len(cast_files()) < 10:
    sys.exit(f"FAIL: only {len(cast_files())} cast files")
if len(files) < 40:
    sys.exit(f"FAIL: only {len(files)} markdown files total")

out = [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(ROOT)}" for p in files]
ROOT.joinpath("state/manifest.sha256").write_text("\n".join(out) + "\n")
print(f"hashed {len(files)} files")