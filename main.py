#!/usr/bin/env python3
"""Early to the Wrong Building.

Entry for make.fun's "The Funniest One-Line Excuse for Being Late".
Writes one short excuse to /output/entry.txt, the file the judge reads.

Why this line: most late excuses blame traffic, alarms or other people.
This one flips it -- the speaker was punctual, just punctual in the wrong
place, and fixing that cost more time than leaving late would have. The
"walk of shame" ending is the voice of a real text to a boss or a friend,
which is what the brief asks for: wit, believability, and a line someone
would actually send.
"""

import os
import sys

EXCUSE = (
    "Sorry I'm late, I arrived early at the wrong building "
    "and had to do the walk of shame to the right one."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140  # the scorer's cap for a valid entry


def check(line: str) -> None:
    """Fail loudly rather than submit an entry the gate would refuse."""
    if not line.strip():
        raise ValueError("excuse is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, cap is {MAX_CHARS}")


def write_entry(path: str = OUTPUT_PATH) -> str:
    check(EXCUSE)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    return EXCUSE


def main() -> int:
    line = write_entry()
    print(line)
    print(f"({len(line)} chars, written to {OUTPUT_PATH})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
