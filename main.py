#!/usr/bin/env python3
"""The Printer Excuse Open -- writes one excuse line to /output/entry.txt.

Gate: UTF-8 text, 1-160 characters, not only whitespace.
Judge: pairwise comedy judge; the line must be a real excuse for the
printer failing at the worst possible moment, one spoken breath, fresh
(no stock paper-jam / toner / error-code lines), sounding like something
a person would actually blurt out at the machine.
"""

import os

ENTRY = (
    "The printer aced the test page, then took one look at my deadline "
    "and refused \u2014 it's not broken, it's just judgmental."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
