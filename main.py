#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes the dog's one-line Yelp review to output/entry.txt.
"""
import os

ENTRY = "★★ He hides my pills in cheese and thinks he's clever. I hide mine in his lunch now. He hasn't missed a dose in a week. I haven't taken one."


def main():
    stripped = ENTRY.strip()
    if not 1 <= len(stripped) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(stripped)}")
    if stripped != ENTRY:
        raise ValueError("entry must not start or end with whitespace")
    os.makedirs("output", exist_ok=True)
    path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise ValueError("read-back mismatch: entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
