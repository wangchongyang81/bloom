# Ledger — ratios, assertions, envelopes

Derived from `bible/chapter-map.md`. If the two disagree, the map
wins for chapter figures and this file wins for the break table.

## Headline

    total wc        120,000
    sex             36,230      30.19%
    dialogue        48,000      40.00%
    description     35,770      29.81%
    chapters        40          all 3,000

Average sex is 30.19%, inside the 30% ± 1% band. Dialogue is 40.0%
flat with no variance — 1,200 every chapter, no chapter below.

## Band checks

    floor    >6%      min 9.00%  (ch40, 270)      PASS
    ceiling  <40%     max 39.67% (ch12, 1,190)    PASS
    band 20-40        40/40                       PASS
    dlg >= 1,200      40/40                       PASS

## Ratchet

Sex must be >= the previous chapter, unless the pair is a declared
break. Declared breaks, eight, one per boundary, none reused:

    pair     boundary    figure          direction
    10-11    Arc10/11    930 → 900       down
    26-27    Arc16/17    1050 → 900      down
    33-34    Arc22/23    1110 → 870      down
    34-35    Arc23/24    870 → 840       down
    12-13    Arc8/9      1190 → 900      down
    16-17    Arc9/10     960 → 900       down
    20-21    Arc12/13    1050 → 900      down
    39-40    Arc26/27    900 → 270       down

Every other pair is up or flat. Flat pairs are legal without
declaration; the eight above are the only decreases in the book.

## Envelope (the two numbers that define it)

    hottest   ch12   1,190   39.67%
    coolest   ch40     270    9.00%

Leave both alone during drafting. Every other chapter sits between
them and is tuned relative to them.

## Sobriety

Ten chapters go celibate in the prose while carrying their figure in
fewer, denser scenes:

    3, 11, 15, 16, 20, 24, 29, 32, 36, 38

25.0% of the book. Maximum consecutive run is 2 (ch15-16). No run
longer than 2 anywhere.

Ch36 is the death chapter. It is not exempt.

## Per-arc budget

    arc chs   wc    sex   dlg   desc
    1   2   6000   1800  2400   1800
    2   1   3000    900  1200    900
    3   3   9000   2700  3600   2700
    4   1   3000    900  1200    900
    5   1   3000    900  1200    900
    6   2   6000   1860  2400   1740
    7   1   3000    900  1200    900
    8   2   6000   2090  2400   1510
    9   3   9000   2880  3600   2520
    10  1   3000    900  1200    900
    11  2   6000   1800  2400   1800
    12  2   6000   1950  2400   1650
    13  1   3000    900  1200    900
    14  1   3000    900  1200    900
    15  1   3000    900  1200    900
    16  2   6000   1950  2400   1650
    17  2   6000   1800  2400   1800
    18  1   3000    900  1200    900
    19  1   3000    900  1200    900
    20  1   3000    900  1200    900
    21  1   3000    900  1200    900
    22  1   3000   1110  1200    690
    23  1   3000    870  1200    930
    24  2   6000   1680  2400   1920
    25  1   3000    870  1200    930
    26  2   6000   1800  2400   1800
    27  1   3000    270  1200   1530
            120000  36230 48000  35770

Arc 22 is the tightest at 690 description words and needs them — it
is the arc's thesis. Arc 27 at 1,530 is the largest and it is the
ending.

## Assertions

`tools/check_ledger.py` runs these and exits non-zero on any fail.

    assert wc == 120000
    assert all(ch.wc == 3000)
    assert all(0.06 < ch.sex / ch.wc < 0.40)
    assert abs(total.sex / total.wc - 0.30) <= 0.01
    assert sum(dlg, chs) == 48000
    assert all(ch.dlg == 1200)
   assert pair_count(breaks) == 8
    assert set(breaks) == {10-11, 12-13, 16-17, 20-21, 26-27, 33-34, 34-35, 39-40}
    for i in 1..39:
        assert sex(i+1) >= sex(i) or pair(i, i+1) in breaks
    assert all(len(run) <= 2 for run in sober_runs)
    assert max(sex) == 1190 and argmax == 12
    assert min(sex) == 270 and argmin == 40

## Notes
- The map's break table listed flat pairs at Arc10/11, Arc16/17,
  Arc22/23 and Arc23/24 and called it eight rows. There are eight
  real decreases and they are the eight above.
- `36-37` is a genuine rise (840 → 870) and needs no declaration.
- If a draft chapter lands on exactly 40.00% it fails the ceiling.
  Ch12's 1,190 is the hard stop.
- The envelope pair is asserted, so a re-tune that moves ch12 or
  ch40 fails loudly rather than drifting.