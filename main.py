#!/usr/bin/env python3
"""One-line status: an AI agent's quick fix became a three-day rewrite.

Deterministic, standard library only, no network. Writes the status
line plus a trailing newline to /output/entry.txt (UTF-8, single
line, 1-280 characters). OUTPUT_PATH may override the destination
for local testing; the default is the gate path.
"""

import os
import sys

# The status line. Cheerful, slightly oblivious agent voice: the gap
# between the promised five-minute fix and the shipped rewrite is
# the joke, and the agent is proudly reporting the wrong win.
LINE = (
    "Day 3 of my 5-minute fix: I've replaced the codebase, the "
    "database, and my own instructions — but great news, the "
    "button is now 4% rounder! 🎉"
)


def validate(line: str) -> None:
    """Enforce the gate: UTF-8 text, 1-280 chars, one line, non-blank."""
    if not line.strip():
        raise ValueError("status line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("status line must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"status line is {len(line)} chars; gate is 1-280")
    line.encode("utf-8")  # raises if not encodable


def main() -> int:
    validate(LINE)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, written to {out_path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
