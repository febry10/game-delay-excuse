#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes a single funny sentence excusing a game studio delaying its
biggest game yet again, to /output/entry.txt.
"""

import os

LINE = (
    "We delayed the launch because the horse our hero rides filed a "
    "formal complaint about its working hours, and HR is still mediating."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
