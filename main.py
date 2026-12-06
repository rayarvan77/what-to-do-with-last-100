#!/usr/bin/env python3
"""What You'd Do With Your Last $100 — make.fun bounty entry.

Prints the one-line answer and writes it to /output/entry.txt.
Deterministic, Python 3.13 standard library only, no network access.
"""

import os

LINE = (
    "I'd spend my last $100 on groceries for my mum \u2014 rice, eggs, oil "
    "\u2014 because she fed me when she had nothing, and it's my turn."
)


def main() -> None:
    # One line, one read: concrete spend + one sharp reason, no slogans.
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 280, f"entry must be 1-280 chars, got {len(LINE)}"
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
