#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry.

Writes exactly one emoji to /output/entry.txt: nothing else, no words,
no trailing newline. The pick: a single drop of blood.

Why this glyph, for today (2026-12-05): BTC flash-crashed ~17% to ~$40,800
before settling near $42,860, ETH fell ~17% to ~$1,295, and ~$3.8B of
positions were liquidated in a day. That is not a dip, a correction, or a
red day. That is a bloodbath — and one drop of blood says it in a single
glyph, deadpan, with no caption needed.
"""

import os

ENTRY = "\U0001FA78"  # 🩸 DROP OF BLOOD

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
