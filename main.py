#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes one vivid line promoting Indonesia to /output/entry.txt.
The line is judged on how vivid the picture is, how persuasive it is,
and how badly the reader wants to book a ticket.
"""

import os
import sys

# One line, at most 280 characters, promoting Indonesia to the world.
LINE = (
    "Wake up to sunrise over Mount Bromo, swim with manta rays off Komodo "
    "by noon, and end the day with sizzling satay and cold Bintang as "
    "gamelan drifts through the warm Bali night — Indonesia isn't a trip, "
    "it's the one you'll measure every other trip against."
)

MAX_CHARS = 280


def validate(line: str) -> None:
    """Gate: 1-280 characters, non-whitespace, single line, UTF-8.

    Also requires the line to be promotion copy, not a fragment: it must
    name Indonesia, end with terminal punctuation, and carry no sloppy
    spacing (no leading/trailing whitespace, no double spaces).
    """
    if not line or not line.strip():
        raise ValueError("line is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the 280 limit")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "  " in line:
        raise ValueError("line contains double spaces")
    if "Indonesia" not in line:
        raise ValueError("line must name Indonesia")
    if line[-1] not in ".!?":
        raise ValueError("line must end with terminal punctuation")
    line.encode("utf-8")  # raises if not valid UTF-8


def main() -> int:
    if "--check" in sys.argv[1:]:
        validate(LINE)
        print(f"OK: {len(LINE)} chars, gate passes")
        return 0
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    validate(LINE)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify byte-for-byte.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("written file does not match the line")
    print(f"Wrote {len(LINE)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
