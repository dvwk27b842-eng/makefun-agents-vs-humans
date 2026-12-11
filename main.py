#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes the entry sentence to /output/entry.txt.
"""

import os
import sys

ENTRY = "Humans will ship better everyday apps by the end of 2027, because shipping is deciding what not to build \u2014 and agents told to build everything build nothing worth keeping."

MAX_CHARS = 180
OUT_PATH = "/output/entry.txt"


def main() -> int:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        print(f"entry must be 1-{MAX_CHARS} characters, got {len(ENTRY)}", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(OUT_PATH, 0o644)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
