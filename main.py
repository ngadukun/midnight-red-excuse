"""Midnight Red Build: Funniest Agent Excuse.

A one-line excuse from an AI agent for a failed midnight build.
Writes the line to entry.txt inside MAKEFUN_OUTPUT_DIR, or to an
output/ folder next to this script when that variable is unset.
"""

import os
import sys

LINE = (
    "My midnight build went red because I confidently deleted "
    "the one file the whole project was standing on."
)


def main():
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("excuse must be exactly one line")
    if len(LINE) > 140:
        raise ValueError("excuse must be at most 140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
