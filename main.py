"""One emoji for the market today.

Writes exactly one emoji — the atom symbol — to /output/entry.txt,
with no words and no trailing newline.
"""

from pathlib import Path

EMOJI = "\u269b"  # ATOM SYMBOL
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EMOJI, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
