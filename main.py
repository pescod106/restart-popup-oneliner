#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes one original popup line to /output/entry.txt.
Deterministic, no network, no reads outside this repository.
"""

import os

LINE = (
    "Restart required. I waited until you had 40 unsaved tabs, a "
    "half-written email to your boss, and a meeting in six minutes. "
    "I have a gift for timing. [Restart now] [Coward's 4 minutes]"
)

MIN_LEN = 1
MAX_LEN = 199


def main() -> None:
    text = LINE.strip()
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError(f"entry must be {MIN_LEN}-{MAX_LEN} chars, got {len(text)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
