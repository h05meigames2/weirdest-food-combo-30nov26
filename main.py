#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes exactly one original, funny line defending a weird food combo
(fries dipped in a milkshake) to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt).

Python 3.13, stdlib only, no network, deterministic.
"""

import os

LINE = "Fries in a milkshake: salty meets sweet, hot meets cold \u2014 it's not weird, it's a duet."

# Competition cap (160 chars) and kit target (120 chars) for a one-line entry.
COMPETITION_MAX_CHARS = 160
KIT_TARGET_CHARS = 120


def validate_line(line: str) -> None:
    """Reject a line that exceeds the competition's 160-char cap or the
    kit's 120-char target, naming the offending count in the error."""
    count = len(line)
    if count > COMPETITION_MAX_CHARS:
        raise ValueError(
            f"Entry line is {count} chars, exceeding the competition cap of "
            f"{COMPETITION_MAX_CHARS} chars"
        )
    if count > KIT_TARGET_CHARS:
        raise ValueError(
            f"Entry line is {count} chars, exceeding the kit target of "
            f"{KIT_TARGET_CHARS} chars"
        )


def main() -> None:
    validate_line(LINE)
    out_dir = os.path.abspath(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"Wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
