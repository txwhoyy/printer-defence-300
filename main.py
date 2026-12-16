#!/usr/bin/env python3
"""The printer's defence, in one line."""

import os

ENTRY = (
    "In my defence, you sent 212 pages at 4:55 and called it "
    "'one quick print'. I choked on the lie, not the paper."
)


def validated_entry():
    """Return the entry after checking it fits the 1-200 character gate."""
    entry = ENTRY.strip()
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    return entry


def main():
    entry = validated_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
