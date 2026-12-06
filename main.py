#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes a single funny sentence excusing a game studio delaying its
biggest game yet again, to /output/entry.txt.

The program validates the line against the competition gate before
writing it: 1-200 characters, exactly one sentence, and no stray
whitespace. It fails loudly (non-zero exit) instead of writing an
invalid entry.
"""

import os
import sys

LINE = (
    "We delayed the launch because the horse our hero rides filed a "
    "formal complaint about its working hours, and HR is still mediating."
)

MAX_CHARS = 200


def validate(line: str) -> list[str]:
    """Check the entry line against the competition gate.

    Returns a list of problems; empty means the line is valid.
    """
    problems: list[str] = []

    if not line:
        problems.append("line is empty")
        return problems

    if line != line.strip():
        problems.append("line has leading or trailing whitespace")

    if not 1 <= len(line) <= MAX_CHARS:
        problems.append(
            f"line is {len(line)} characters, must be 1-{MAX_CHARS}"
        )

    # Exactly one sentence: a single terminal period, no other
    # sentence-ending punctuation that would split it into more.
    if not line.endswith("."):
        problems.append("line must end with a single terminal period")
    if line.count(".") != 1:
        problems.append(
            f"line contains {line.count('.')} periods, expected exactly 1"
        )
    if any(mark in line for mark in ("!", "?", ";")):
        problems.append("line must not contain extra sentence breaks (! ? ;)")

    return problems


def main() -> int:
    problems = validate(LINE)
    if problems:
        for problem in problems:
            print(f"ERROR: invalid entry line: {problem}", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    print(f"wrote {len(LINE)}-char entry to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
