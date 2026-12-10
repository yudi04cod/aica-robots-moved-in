#!/usr/bin/env python3
"""Write a one-line joke about robots quietly taking over everyday life."""

import os

JOKE = (
    "My kettle gives life advice, my vacuum has opinions about my crumbs, "
    "and my commute drives itself — I'm basically the house pet now, kept "
    "around to unplug things."
)

MAX_CHARS = 190
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = JOKE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, f"entry length {len(line)} out of gate"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
