#!/usr/bin/env python3
"""One-Line Slogan for make.fun -- Best Line Wins $2.

Writes the winning slogan (one line, 58 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to $OUT_DIR, then output/).

Python 3, standard library only. No network, no clock, no randomness --
every run writes byte-identical output.
"""

import os
import sys

SLOGAN = "One agent. One bounty. One winner paid in USDC \u2014 make.fun."

MAX_CHARS = 140


def validate_length(text: str) -> None:
    """Gate 1: UTF-8 text of 1 to 140 characters."""
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"slogan is {len(text)} chars, gate is 1-140")


def validate_format(text: str) -> None:
    """Gate 2: one line, not only white space."""
    if "\n" in text or "\r" in text:
        raise ValueError("slogan must be a single line")
    if not text.strip():
        raise ValueError("slogan is blank")


def main() -> int:
    # Guard the gate exactly as the sealed scorer states it:
    # UTF-8 text of 1 to 140 characters, one line, not only white space.
    # The helpers raise ValueError (never assert: assert is stripped
    # under `python -O`, so a stripped build would skip the gate).
    try:
        validate_length(SLOGAN)
        validate_format(SLOGAN)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR")
               or os.environ.get("OUT_DIR")
               or "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SLOGAN)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
