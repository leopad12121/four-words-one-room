#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line of direct speech (at most 140 characters, with at most one
sentence of context before it) to /output/entry.txt, and prints it.
Deterministic: the same text on every run, no input, no randomness.
"""

import os
import sys

ENTRY = 'At my leaving do, mid-toast to the boss: "Wait \u2014 you\'re still here?"'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    sys.stdout.write(ENTRY)


if __name__ == "__main__":
    main()
