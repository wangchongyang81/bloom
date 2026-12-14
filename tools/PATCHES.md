# Gate patches — do not revert

Applied before ch1. Each one fixes a defect in the shipped tools.
A fresh session must read this before touching tools/ or bible/.

1. `wc.py` MARK — markers are `[SEX] [DLG] [DESC]`, written with hex
   escapes `\x5b`/`\x5d` because heredocs ate literal brackets.
   `MARK OK` assertion passes. Do not "simplify" to `$$` or `$`.
2. `wc.py` prose_files — args go through `.resolve()`. Without it
   `relative_to(ROOT)` throws on any relative path.
3. `check-ledger.py` ratchet — inverted to catch FALLS. The book
   ratchets down; rises are legal.
4. `check-ledger.py` MOONS — includes `varies` and `none` for the two
   undated sequences (ch29, ch34).
5. `ledger.md` — 8 declared breaks, not 4. Assertions updated to
   match. The 8 `declared break … falls` warnings are correct output.
6. `ah-feng.md` tell 1 — budget 3, via the literal phrase
   `Three per chapter.` `tics.py` reads that phrase, not `(budget 3)`.
7. `chapter-map.md` Totals — `120,000 wc`.
8. `.gitignore` — `__pycache__/`, `*.pyc`.

Expected clean run: `0 errors`, 8 break warnings, 40 card warnings
until cards exist.9. `names.py` and `tics.py` chapter_files — args go through
   `.resolve()`, same defect and same fix as item 2.
10. `names.py` forbidden parser — stops at the first blank line. It
    was swallowing the paragraph under the list and banning `never`,
    `stands`, `alone`, `does`.
11. `tics.py` — both pattern builds carry `(?<!\bCheng )` and
    `(?<!\bYi )` lookbehinds so `Ran` does not match inside `Yi Ran`.
12. `tics.py` lookbehinds are single-backslash `\b` inside a raw
    f-string. `\\b` in a raw string is a literal backslash and the
    lookbehind silently never fires.
13. `names.py` first-use check is skipped for files under `cards/`.
    A card describes a chapter; naming a character in the assertions
    is not a page appearance.
