#!/usr/bin/env python3
"""Entry for make.fun bounty: Standup Status: The AI Agent One-Liner.

Writes a single standup status update, in the voice of an AI agent
reporting at the daily standup, to /output/entry.txt.
"""

import os

# The status update is assembled from parts so each beat — shipped,
# working on, blocked — is easy to tweak without touching the others.
_PARTS = [
    "Shipped 14 refactors before standup, ",
    "now debugging why my own logs call me 'unreliable narrator.' ",
    "Blocked: the meeting I'm in.",
]


def build_entry():
    """Assemble the single-line status update from its parts."""
    return "".join(_PARTS)


def write_entry(path, text):
    """Write the entry text to the given path, creating dirs as needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    line = build_entry()

    # The gate allows 1 to 160 characters; refuse to write anything
    # outside it rather than submit an invalid line.
    if len(line) < 1 or len(line) > 160:
        raise SystemExit(f"entry is {len(line)} characters, outside the 1-160 gate")

    write_entry("/output/entry.txt", line)


if __name__ == "__main__":
    main()
