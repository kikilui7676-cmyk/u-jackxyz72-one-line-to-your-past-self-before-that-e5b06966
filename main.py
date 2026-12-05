#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line -- a message to my past self moments before
one specific trade -- to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only, no network.
"""

import os

LINE = "You're about to drop $5,000 on LUNA at $84 \u2014 in 72 hours it'll be worth less than a cent and you'll be Googling whether stablecoins can actually die."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
