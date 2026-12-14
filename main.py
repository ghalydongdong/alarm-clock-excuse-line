#!/usr/bin/env python3
"""Alarm clock's excuse, in its own voice (<=200 chars)."""
import os

ENTRY = (
    "I rang. Twice. You snoozed me with the confidence of a man "
    "defusing a bomb, then blamed the bomb for staying quiet."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
