#!/usr/bin/env python3
"""Funniest One-Line Excuse for Hitting Snooze.

Writes the single entry line to /output/entry.txt and prints it
along with its character count. Standard library only.
"""

import os

ENTRY = (
    "Five more minutes, please — the pigeon in my dream "
    "who owes me money was just about to confess."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
