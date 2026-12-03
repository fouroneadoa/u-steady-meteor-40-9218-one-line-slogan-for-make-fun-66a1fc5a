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


def main() -> int:
    # Guard the gate exactly as the sealed scorer states it:
    # UTF-8 text of 1 to 140 characters, one line, not only white space.
    if not (1 <= len(SLOGAN) <= MAX_CHARS):
        print(f"error: slogan is {len(SLOGAN)} chars, gate is 1-140",
              file=sys.stderr)
        return 1
    if "\n" in SLOGAN or "\r" in SLOGAN:
        print("error: slogan must be a single line", file=sys.stderr)
        return 1
    if not SLOGAN.strip():
        print("error: slogan is blank", file=sys.stderr)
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
