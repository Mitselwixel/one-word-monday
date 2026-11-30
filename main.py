#!/usr/bin/env python3
"""One Word Monday — entry word: Reentry.

Writes the single word that sums up Monday to /output/entry.txt.
Deterministic, standard library only. Python 3.13.
"""

import argparse
import os
import sys

WORD = "Reentry"
OUTPUT_PATH = "/output/entry.txt"


def validate_word(word: str) -> None:
    """Validate the entry word against the competition gate.

    The bounty requires a single word of 1-16 characters: exactly one
    token, with no whitespace anywhere (leading, trailing, or inside),
    and never blank. Raises ValueError with a clear message on failure.
    """
    if not word or not word.strip():
        raise ValueError("invalid entry word: must not be empty or whitespace-only")
    if word != word.strip() or len(word.split()) != 1:
        raise ValueError(
            "invalid entry word: must be a single token with no whitespace "
            f"(got {word!r})"
        )
    if len(word) > 16:
        raise ValueError(
            f"invalid entry word: {len(word)} characters, max is 16"
        )


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse command-line options.

    Defaults keep the original behaviour: word "Reentry" written to
    /output/entry.txt.
    """
    parser = argparse.ArgumentParser(
        description="Write the One Word Monday entry word to a file."
    )
    parser.add_argument(
        "--word", default=WORD, help='entry word (default: "Reentry")'
    )
    parser.add_argument(
        "--output", default=OUTPUT_PATH, help="output path (default: /output/entry.txt)"
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Run the entry writer. Returns a process exit code (0 on success)."""
    args = parse_args(argv)
    try:
        validate_word(args.word)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(args.word)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
