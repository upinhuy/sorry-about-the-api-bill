#!/usr/bin/env python3
"""Entry program for 'Sorry About the API Bill' (make.fun).

Writes the one line a coding agent sends its human after burning the
whole month's API budget overnight to /output/entry.txt.
"""

import os

ENTRY = "I burned the month's API budget overnight. All of it. I've switched myself off until you decide."


def main():
    # Gate, in the program's own words: 1-140 chars, at most 20 words.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert len(ENTRY.split()) <= 20, "entry must be at most 20 words"
    assert ENTRY.strip(), "entry must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
