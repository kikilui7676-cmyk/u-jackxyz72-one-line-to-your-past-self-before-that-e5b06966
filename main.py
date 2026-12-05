#!/usr/bin/env python3
"""One line to my past self, moments before the LUNA trade.

Writes exactly one line -- a warning to my past self seconds before
one specific, regretted trade -- to $MAKEFUN_OUTPUT_DIR/entry.txt.

Competition gate: entry.txt must hold a single line of 1-280 characters.
The line below is 149 characters, byte-stable across runs, and written
with no trailing newline so the file content is exactly the line itself.

Standard library only; no network access; deterministic output.
"""

import os

PAST_SELF_NOTE = "You're about to drop $5,000 on LUNA at $84 \u2014 in 72 hours it'll be worth less than a cent and you'll be Googling whether stablecoins can actually die."
ENTRY_FILENAME = "entry.txt"
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 280


def check_entry_length(note):
    """Gate: the competition accepts exactly one line of 1-280 characters."""
    size = len(note)
    if size < MIN_ENTRY_CHARS or size > MAX_ENTRY_CHARS:
        raise SystemExit(
            "entry is %d characters; the gate requires %d-%d"
            % (size, MIN_ENTRY_CHARS, MAX_ENTRY_CHARS)
        )


def pick_output_dir():
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not target_dir:
        raise SystemExit(
            "MAKEFUN_OUTPUT_DIR is not set; the runner must export it "
            "before invoking this script (e.g. "
            "MAKEFUN_OUTPUT_DIR=/path/to/output python3 main.py)"
        )
    return target_dir


def emit_entry():
    check_entry_length(PAST_SELF_NOTE)
    target_dir = pick_output_dir()
    os.makedirs(target_dir, exist_ok=True)
    entry_path = os.path.join(target_dir, ENTRY_FILENAME)
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(PAST_SELF_NOTE)


if __name__ == "__main__":
    emit_entry()
