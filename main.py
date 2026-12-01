#!/usr/bin/env python3
"""One-Line Language Roast - make.fun program/v1 entry.

Writes one line (134 characters) roasting TypeScript to /output/entry.txt.

Deterministic: no input, no randomness, no network, standard library only.
The roast names its language in the words alone, and packs the punch into
the last few words.
"""

import os

LINE = "TypeScript is JavaScript with a chaperone \u2014 it proofreads every line, then deletes all its notes at runtime and waves the bug through."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
