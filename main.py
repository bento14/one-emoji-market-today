#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry (v2).

Writes exactly one emoji to /output/entry.txt: nothing else, no words,
no trailing newline. The pick: the atom symbol.

Why this glyph, for today (2026-12-06): the market did not fall on a chart
pattern or a tweet. On 2026-12-02 the NSA, the White House cyber office and
CISA urged faster migration to post-quantum cryptography, and Bitcoin has
since fallen ~25% in a week to ~$43,000, with a record ~$4B of realized
losses in a single day and ~$3.7B of positions liquidated. The
trillion-dollar market was felled by physics. One atom symbol says who
did it — deadpan, with no caption needed.
"""

import os

ENTRY = "\u269b"  # ⚛ ATOM SYMBOL

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
