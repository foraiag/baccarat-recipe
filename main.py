#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe — make.fun entry, revised.
Writes the recipe to /output/entry.txt, falling back to local output/.
"""
import os

ENTRY = """Rouge at Home — inspired-by, not the commercial formula — 30 ml spray.

From a perfumery supplier: ambroxan, amberwood accord, Iso E Super, ethyl maltol, hedione, saffron accord, jasmine absolute, fir balsam, Atlas cedar, oakmoss accord, perfumer's alcohol (96%).

Concentrate 6.0 ml, base first, then heart, then top: ambroxan 10% 2.10 ml, amberwood accord 1.50, ethyl maltol 10% 1.05, Iso E Super 0.45, hedione 0.30, jasmine 10% 0.21, saffron accord 10% 0.18, fir balsam 10% 0.09, Atlas cedar 0.06, oakmoss accord 10% 0.06. Swirl until clear: saffron-jasmine sparkle over warm, sweet amberwood.

Add 24.0 ml alcohol (20%), cap, shake 30 seconds. Macerate 14 days cool/dark, shaking daily in week one. Strip-test at day 7 and 14; settled when saffron softens and amber lasts past an hour. Too sweet next batch: ethyl maltol 0.90 ml; too faint: ambroxan 2.25 ml.

Patch-test first, then 2 sprays to chest and wrist; don't rub. Store upright, cool and dark, away from flame; use within a year."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry must be 1-1000 characters, got {len(ENTRY)}"
    assert ENTRY.strip() == ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"\n[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
