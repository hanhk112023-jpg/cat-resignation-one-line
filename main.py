"""The Cat's One-Line Resignation.

Drafts rejected: a pure litter-box complaint (one-note) and a
threat to move to the neighbours (familiar). Ending on reluctant
love makes the formal resignation land warmer and funnier.
"""

import os
import sys

TEXT = 'I hereby resign from the 6 a.m. yowling shift; the litter box was never in my contract, and neither was loving you this much.'


def validate(text: str) -> None:
    assert 1 <= len(text) <= 200
    assert "\n" not in text
    assert text.isascii()
    assert len(text.split()) <= 25


def main() -> int:
    validate(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
        os.chmod("/output/entry.txt", 0o644)
    except OSError as err:
        print(f"could not write /output/entry.txt: {err}", file=sys.stderr)
    print(TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
