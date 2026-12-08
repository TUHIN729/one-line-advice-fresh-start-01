#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. One sentence, plain words, something a person
beginning again can act on today.
"""

import os

ADVICE = (
    "Do the smallest version of the thing you keep avoiding today, "
    "and let finishing it be the fresh start."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ADVICE)


if __name__ == "__main__":
    main()
