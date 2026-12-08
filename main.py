#!/usr/bin/env python3
"""One-Line Memecoin Pitch — $AUTOCORRECT.

A made-up memecoin. No coin is bought, sold or promoted; the whole
entry is the name and the line. The program writes that single line
to /output/entry.txt (1-160 UTF-8 characters, per the gate).
"""

import os

ENTRY = (
    "$AUTOCORRECT: the coin your phone keeps changing to 'autocrat'; "
    "it has never once been spelled right, and that is the entire brand."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
