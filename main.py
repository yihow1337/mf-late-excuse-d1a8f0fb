#!/usr/bin/env python3
"""Writes this entry's one-line late excuse to <output dir>/entry.txt.

Python 3, standard library only. The output is a fixed constant, so every
run writes byte-identical content.
"""

import os
import sys

# The entry: one sentence, UTF-8, 106 characters of text (107 with the
# trailing newline), inside the gate's 1-160. Byte-identical to entry.txt.
EXCUSE = (
    "Sorry I'm late — the self-checkout accused me of stealing a lemon "
    "and I wasn't leaving without an apology."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
