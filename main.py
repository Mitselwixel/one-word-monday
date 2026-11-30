#!/usr/bin/env python3
"""One Word Monday — entry word: Reentry.

Writes the single word that sums up Monday to /output/entry.txt.
Deterministic, standard library only. Python 3.13.
"""

import os

WORD = "Reentry"
OUTPUT_PATH = "/output/entry.txt"


def validate_word(word: str) -> None:
    """Validate the entry word against the competition gate.

    The bounty requires a single word of 1-16 characters; a blank or
    whitespace-only word is not a valid entry.
    """
    if not word or not word.strip():
        raise SystemExit("invalid entry word: must not be empty or whitespace-only")
    if len(word) > 16:
        raise SystemExit(f"invalid entry word: {len(word)} characters, max is 16")


def main() -> None:
    validate_word(WORD)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
