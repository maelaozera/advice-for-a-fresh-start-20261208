#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over
to /output/entry.txt.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# Named parts of the single advice line, assembled in order.
PART_OPENING = "Start with one small thing you can finish today, "
PART_CLOSING = "and let that done thing be your proof you can begin again."


def build_advice():
    """Assemble the one-line advice from its named parts."""
    parts = [PART_OPENING, PART_CLOSING]
    return "".join(parts)


def write_entry(text, path=OUTPUT_PATH):
    """Write the advice as a single line to the output file."""
    if not 1 <= len(text) <= 120:
        raise ValueError("advice must be 1-120 characters long")
    if "\n" in text or "\r" in text:
        raise ValueError("advice must be a single line")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    advice = build_advice()
    write_entry(advice)


if __name__ == "__main__":
    main()
