#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire.

Writes one line that sells sunscreen to a vampire to entry.txt.

Standard library only. No network. The output directory comes from
MAKEFUN_OUTPUT_DIR and defaults to /output.

Why this line wins: it pits immortality against one sunbeam, so the
vampire's one weakness becomes the joke, then closes with a concrete
buy-now payoff, "take your noon back", instead of a vague promise.
"""

import os
import sys

# The winning line: exactly 117 characters, single line, no trailing newline.
ENTRY = (
    "Vampire, you turned immortal and still let a sunbeam ruin your "
    "whole day. Buy this sunscreen and take your noon back."
)

MIN_LEN = 1
MAX_LEN = 199


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Gate: one line, 1-199 characters, no newlines, valid UTF-8.
    # Anything outside the gate fails loudly instead of writing a bad entry.
    text = ENTRY
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        raise ValueError(
            f"entry length {len(text)} is outside {MIN_LEN}-{MAX_LEN} characters"
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
