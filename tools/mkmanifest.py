#!/usr/bin/env python3
import hashlib, sys
from paths import ROOT, FACTS, BIBLE, CAST, VOICE, CARDS, md_files

files = md_files()
if len(files) < 15:
    sys.exit(f"FAIL: only {len(files)} markdown files total")

out = [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(ROOT)}" for p in files]
ROOT.joinpath("state/manifest.sha256").write_text("\n".join(out) + "\n")
print(f"hashed {len(files)} files "
      f"(facts 1, bible {len(list(BIBLE.glob('*.md')))}, cast {len(list(CAST.glob('*.md')))}, "
      f"voice {len(list(VOICE.glob('*.md')))}, cards {len(list(CARDS.glob('*.md')))})")