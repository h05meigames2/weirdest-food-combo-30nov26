#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes exactly one original, funny line defending a weird food combo
(fries dipped in a milkshake) to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt).

Python 3.13, stdlib only, no network, deterministic.
"""

import os

LINE = "Fries in a milkshake: salty meets sweet, hot meets cold \u2014 it's not weird, it's a duet."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"Wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
