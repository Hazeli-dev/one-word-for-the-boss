#!/usr/bin/env python3
"""Print the winning one-word description of the boss.

Entry for make.fun's 'One Word for the Boss' bounty.
Writes exactly one word — "Seagull" (7 characters, no trailing
newline in the file) — to stdout and to /output/entry.txt for
the grader. The seagull manager: flies in, makes a lot of noise,
leaves a mess behind, and flies off.
No network, no dependencies, no randomness: deterministic,
so every run produces the identical output.
"""

import os

WORD = "Seagull"


def main() -> None:
    print(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
