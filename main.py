#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe — make.fun entry, revised.
Writes the recipe to /output/entry.txt, falling back to local output/.
"""
import os

ENTRY = """Rouge at Home — inspired-by, not the commercial formula — 10 ml spray.

Buy from a perfumery supplier: ambroxan, amberwood accord, Iso E Super, ethyl maltol (sugar-cane sweetness), saffron accord, jasmine absolute, hedione, fir balsam, Atlas cedar, oakmoss accord, perfumer's alcohol (96%).

Concentrate, 2.0 ml — in a glass vial mix base first, then heart, then top: ambroxan 10% 0.70 ml, amberwood accord 0.50, ethyl maltol 10% 0.35, Iso E Super 0.15, hedione 0.10, jasmine 10% 0.07, saffron accord 10% 0.06, fir balsam 10% 0.03, cedar 0.02, oakmoss accord 10% 0.02. Swirl till clear: saffron-jasmine sparkle over warm amber, never shouting.

Dilute with 8.0 ml alcohol (20% strength), cap, shake 30 seconds. Macerate 14 days dark, shaking daily week one; it rounds as woods settle. Too sweet? Cut ethyl maltol 0.05 ml next batch; too faint, add ambroxan 0.05.

Wear: patch-test, then 2 sprays, chest and wrist; don't rub. Store cool/dark/upright, away from flame; use within a year."""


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
