#!/usr/bin/env python3
import hashlib
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
out = []
for p in sorted(ROOT.joinpath("bible").rglob("*")):
    if p.is_file():
        out.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(ROOT)}")
ROOT.joinpath("state/manifest.sha256").write_text("\n".join(out) + "\n")
print(f"hashed {len(out)} files")