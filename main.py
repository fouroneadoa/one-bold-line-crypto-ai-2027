#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold one-line prediction to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to $OUT_DIR). Stdlib only.
"""

import os
import sys

LINE = (
    "In 2027, the largest single buyer of NVIDIA H200 GPUs will pay in "
    "USDC from an AI agent's wallet \u2014 38,400 cards, and not one human "
    "name on the invoice."
)


def validate(line: str) -> None:
    """Gate: 1-200 characters, exactly one line, not only whitespace."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, must be 1-200")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")
    if not line.strip():
        raise ValueError("line must not be only whitespace")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR (or OUT_DIR) is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
