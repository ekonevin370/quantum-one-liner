#!/usr/bin/env python3
"""Quantum One-Liner Sprint — make.fun entry.

Writes exactly one funny line (at most 280 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Python 3.13 standard library only.
"""

import os

LINE = (
    "I ran your question through 4,096 parallel universes. "
    "In every single one, the answer is still: "
    "'Have you tried turning it off and on again?'"
)


def main() -> None:
    # Guard the gate before writing: exactly one line, 1-280 chars.
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, f"entry is {len(line)} chars, must be 1-280"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
