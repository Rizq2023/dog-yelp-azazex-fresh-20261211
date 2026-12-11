#!/usr/bin/env python3
"""Your Dog's One-Line Yelp Review of Living With You.

Writes the dog's one-line Yelp review to output/entry.txt.
"""
import os

ENTRY = "★★ He hides my pills in cheese, so I inspect every slice and bill him one sausage per search. The cheese budget tripled and the pills still get through."


def main():
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(ENTRY)}")
    os.makedirs("output", exist_ok=True)
    with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
