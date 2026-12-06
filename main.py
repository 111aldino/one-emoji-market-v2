#!/usr/bin/env python3
"""One Emoji for the Market Today — single glyph entry.

Writes exactly one emoji codepoint to /output/entry.txt as UTF-8
without newline, spaces, or any other characters.
"""
import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Headstone U+1FAA6 — RIP longs after today's liquidation cascade.
    glyph = "\U0001FAA6"
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(glyph)


if __name__ == "__main__":
    main()
