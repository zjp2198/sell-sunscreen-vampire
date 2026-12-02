#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes the one-line pitch to /output/entry.txt.

The pitch: the sun has killed every vampire the buyer ever knew, and this
bottle is what makes him the first one it merely inconveniences.
"""

import os

LINE = (
    "The sun has killed every vampire you've ever known. "
    "Be the first one it merely inconveniences — SPF 50, now in travel size."
)

MAX_CHARS = 199


def main() -> None:
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} characters, over the 199 limit")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
