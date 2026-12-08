#!/usr/bin/env python3
"""Solana lowest-price prediction entry.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
./entry.txt when the variable is unset): a single predicted lowest SOL
price in USD for the next 24 hours, plus a short reason why.
"""

import os

ENTRY = "SOL bottoms at $57.50 in the next 24 hours — today's $58.72 low already broke and sellers are pressing the $58 support into the Asia session."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Self-check: the gate requires 1-180 UTF-8 chars, non-whitespace,
    # a single line. Fail loudly here rather than shipping a bad entry.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert 1 <= len(written) <= 180, "entry must be 1-180 characters"
    assert written.strip(), "entry must not be only whitespace"
    assert "\n" not in written, "entry must be a single line"


if __name__ == "__main__":
    main()
