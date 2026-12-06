#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes a single funny, believable sentence excusing another delay of a
game studio's biggest game to /output/entry.txt.

Gate: the text must be UTF-8, 1-200 characters, not only whitespace.
"""

import os
import sys

ENTRY = (
    "We're delaying the game again because our horse physics got so "
    "realistic the horses unionized and are now demanding overtime pay."
)


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("error: entry is empty", file=sys.stderr)
        return 1
    if len(text) > 200:
        print(f"error: entry is {len(text)} chars, over the 200 limit",
              file=sys.stderr)
        return 1
    if "\n" in text:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read the file straight back and compare it with what we meant to
    # store. Writing can silently go wrong (a full disk, a bad path), and
    # a quiet mismatch here would be worse than a loud failure.
    with open("/output/entry.txt", encoding="utf-8") as f:
        stored = f.read()
    if stored != text:
        print("error: entry.txt on disk does not match the entry",
              file=sys.stderr)
        return 1
    print(f"Wrote {len(text)} chars to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
