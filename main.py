#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes a single resignation line (1-199 characters) from an alarm clock
to the owner who keeps hitting snooze, to /output/entry.txt.
"""
import os

OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "I hereby resign, effective today: after 1,847 snoozes, I refuse to be "
    "a snooze button with a bell. The kettle has agreed to cover mornings. "
    "It boils, it whistles, it does not negotiate."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 199, f"entry is {len(text)} chars, must be 1-199"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
