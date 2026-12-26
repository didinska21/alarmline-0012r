#!/usr/bin/env python3
"""One Line You Say to Your Alarm: write the one-line entry to /output/entry.txt."""

import os

ENTRY = "Give me till 7:30 and take that version of me — he's punctual, owns matching socks; I'm just the night shift covering for him."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
