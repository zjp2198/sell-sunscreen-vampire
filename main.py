#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — make.fun entry.

Writes the one-line pitch to /output/entry.txt.

The pitch: his daughter's soccer game is at noon, and this bottle is the
difference between a vampire dad in the stands and a small pile of ash —
with a sales closer, because daylight should come free with the purchase.
"""

import os

LINE = (
    "Your daughter's soccer game is at noon. This bottle is the difference "
    "between a vampire dad in the stands and a small pile of ash — SPF 50, "
    "buy one and the daylight's free."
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
