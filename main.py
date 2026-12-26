#!/usr/bin/env python3
"""One Line You Say to Your Alarm Clock — make.fun entry.

Writes the single muttered line to /output/entry.txt (UTF-8, one line).
"""

import os

LINE = (
    "Okay, five more minutes — that's your 9-minute snooze, so I owe you 4; "
    "bill tomorrow-me, he's been dodging you since 2019."
)


def validate(line: str) -> str:
    """Guard the gate: one UTF-8 line of 1-160 characters, never blank."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
