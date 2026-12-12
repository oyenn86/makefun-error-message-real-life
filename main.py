#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins — make.fun entry.

Writes one single-sentence error message for an everyday human problem
(the gym membership you never use) to /output/entry.txt, exactly as the
program/v1 harness requires. No network, no randomness, no arguments:
the output is the same on every run.
"""

import sys

# The winning line (149 characters, 24 words, one sentence, Error 404):
# gym membership renewed, sneakers retired, classic IT advice at the end.
LINE = (
    "Error 404: Motivation not found, your gym membership renewed "
    "but your sneakers filed for retirement, so please try turning "
    "yourself off and on again."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters,
    # not only white space; one sentence, at most 25 words, with a
    # realistic error code.
    if not (1 <= len(LINE) <= 180):
        raise SystemExit("entry line outside the 1-180 character gate")
    if len(LINE.split()) > 25:
        raise SystemExit("entry line is over 25 words")

    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Echo the exact entry to stdout, with no trailing newline.
    sys.stdout.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
