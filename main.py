#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun entry.

Today's market, summed up in exactly one glyph: a single drop of blood.

Why this one, for 2026-12-05: BTC flash-crashed ~17% to ~$40,800 before
settling near $42,860, ETH fell ~17% to ~$1,295, and ~$3.8B of positions
were liquidated in one day. That is not a dip, a correction, or an
ordinary red day. That is a bloodbath — and one drop of blood says it
deadpan, with no caption needed.

The script writes exactly that single emoji to /output/entry.txt:
nothing else, no words, no trailing newline.
"""

from pathlib import Path

# DROP OF BLOOD, U+1FA78. The glyph is derived from its code point
# instead of written as a literal, so the source states exactly which
# character it is.
EMOJI_CODE_POINT = 0x1FA78

ENTRY_FILE = Path("/output/entry.txt")


def todays_emoji() -> str:
    """Return the one emoji that describes today's market."""
    return chr(EMOJI_CODE_POINT)


def ensure_single_emoji(text: str) -> str:
    """Guard: the entry must be exactly one emoji character, nothing else.

    Refuses anything longer, empty, or a different glyph, so a bad pick
    fails loudly here instead of shipping a wrong entry file.
    """
    if len(text) != 1:
        raise ValueError(f"entry must be one character, got {len(text)}")
    if ord(text) != EMOJI_CODE_POINT:
        raise ValueError("entry is not the expected blood-drop glyph")
    return text


def write_entry() -> None:
    """Write the emoji's UTF-8 bytes to the entry file, nothing else."""
    emoji = ensure_single_emoji(todays_emoji())
    ENTRY_FILE.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_FILE.write_bytes(emoji.encode("utf-8"))


if __name__ == "__main__":
    write_entry()
