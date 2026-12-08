#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over
to /output/entry.txt.
"""

import os

ADVICE = (
    "Start with one small thing you can finish today, "
    "and let that done thing be your proof you can begin again."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ADVICE + "\n")


if __name__ == "__main__":
    main()
