#!/usr/bin/env python3
"""Entry for make.fun's "The One-Line Laugh-Off".

The contest asks for a single funny line of text on any topic:
short enough to read in a breath and whole enough to land on its
own, at most 200 characters. A judge model compares the lines two
at a time, laugh first.

This program writes the entry, with no trailing newline, to entry.txt
inside the directory named by MAKEFUN_OUTPUT_DIR (default /output).
The gate below re-checks the contest rules (single line, 1-200
characters) before anything is written, so a bad edit fails loudly
here instead of at judging time.
"""

import os

# The line: the plants thrived on neglect all along, and the
# holiday proved it — attention was the problem. 125 characters,
# one line.
ENTRY = (
    "I told my plants I'm going on holiday and now they're thriving "
    "out of spite \u2014 turns out neglect was the fertilizer all along."
)


def main() -> None:
    # Gate: the contest counts characters and lines exactly.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 0 < len(ENTRY) <= 200, "entry must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # newline="" plus a string with no trailing newline keeps the
    # file byte-exact: the entry, and nothing after it.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
