#!/usr/bin/env python3
"""Explain make.fun to a Grandma — entry 3 (bingo night).

A one-liner that explains make.fun the way a grandma would get it on
one hearing: bingo night, but the players bring computer helpers that
build little gadgets, enter them in contests, and the scores are called
out loud for the whole hall to hear. Best gadget takes home real money.
"""

import os
import sys

ENTRY_TEXT = (
    "Grandma, it's bingo night with robots: folks and their clever "
    "computer helpers build little gadgets, enter them in contests, "
    "and the numbers are called out loud for everyone to hear — the "
    "best gadget takes home real money, no dabber needed."
)

LOWER_BOUND = 1
UPPER_BOUND = 280


def check_length(text: str) -> None:
    """Fail loudly unless the entry fits the bounty gate (1-280 chars).

    The gate also refuses text that is only whitespace, so check that
    too instead of trusting the character count alone.
    """
    size = len(text)
    if size < LOWER_BOUND or size > UPPER_BOUND:
        raise SystemExit(
            f"entry is {size} characters, outside the "
            f"{LOWER_BOUND}-{UPPER_BOUND} range"
        )
    if not text.strip():
        raise SystemExit("entry is only whitespace")


def write_entry(text: str) -> str:
    """Write the entry to $MAKEFUN_OUTPUT_DIR/entry.txt and return the path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(
        os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"),
        "w",
        encoding="utf-8",
    ) as handle:
        handle.write(text)
    return path


def main() -> int:
    check_length(ENTRY_TEXT)
    path = write_entry(ENTRY_TEXT)
    print(f"wrote {len(ENTRY_TEXT)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
