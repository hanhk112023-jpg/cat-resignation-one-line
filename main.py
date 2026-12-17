"""The house cat resigns, formally, in a single line.

A pure litter-box complaint was one-note and moving in with the
neighbours felt familiar. Ending on reluctant love makes the
formal notice land warmer, and funnier, than a simple grievance.
The contract language keeps the cat coolly professional.
"""

import os
import sys

NOTE = (
    "I hereby resign from the 6 a.m. yowling shift; the litter box "
    "was never in my contract, and neither was loving you this much."
)
MAX_WORDS = 25


def check_note(note: str) -> None:
    if len(note.split()) > MAX_WORDS:
        raise ValueError("the resignation runs over 25 words")
    if "\n" in note or not note.isascii():
        raise ValueError("the resignation must be one ASCII line")


def main() -> int:
    check_note(NOTE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as out:
            out.write(NOTE)
        os.chmod("/output/entry.txt", 0o644)
    except OSError as problem:
        print(f"entry.txt not written: {problem}", file=sys.stderr)
    print(NOTE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
