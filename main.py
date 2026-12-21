#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

Writes one line, in the cat's own voice, to /output/entry.txt.
Pure Python standard library, no network, no input files.
"""

import os

LINE = (
    "I didn't knock your mug over; it was hogging my sunbeam, "
    "so I signed the kitchen floor with your coffee."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert "\n" not in text, "entry must be a single line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text + "\n", "entry.txt on disk differs from the entry"
    print(written, end="")


if __name__ == "__main__":
    main()
