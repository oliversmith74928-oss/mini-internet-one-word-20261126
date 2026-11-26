#!/usr/bin/env python3
"""The Internet in One Word — make.fun bounty entry.

Writes a single word describing the whole internet to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Only the Python standard library is used. Output is deterministic:
the same single word, byte for byte, on every run.

The word: "Doomscroll" — the internet distilled to one habit: an
endless feed you cannot stop scrolling, funny because it is true.
"""

import os


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write("Doomscroll")


if __name__ == "__main__":
    main()
