#!/usr/bin/env python3
"""Write the funniest one-line excuse for being late to /output/entry.txt.

make.fun bounty entry: "The Funniest One-Line Excuse for Being Late".

Deterministic: the same single line is written on every run. Only the
Python standard library is used. The output directory is created when
missing and is never deleted.
"""

import os

ENTRY = (
    "The lift stalled with a man eating biryani; he offered me a plate, "
    "and by the time I finished, the meeting had too."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main():
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
