#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

Writes one line of last words from a phone at 1% battery to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line is a fixed, deterministic string. No network, no clock,
no randomness, no reads outside this repository, no writes outside
the output folder.
"""

import os
import sys

ENTRY = "I die as I lived: face-down on the table at 4% brightness, listening to you swear you barely use your phone."

MAX_CHARS = 200


def validate(line: str) -> None:
    """Enforce the sealed gate: UTF-8 text, 1-200 chars, one line."""
    if not line or not line.strip():
        raise SystemExit("entry is empty or only whitespace")
    line.encode("utf-8")  # raises if not valid UTF-8 text
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(line))
        )


def main() -> int:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read the file back and confirm it holds exactly the validated line:
    # a short write or a stray newline must never reach the judge.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise SystemExit("entry.txt does not match the validated line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
