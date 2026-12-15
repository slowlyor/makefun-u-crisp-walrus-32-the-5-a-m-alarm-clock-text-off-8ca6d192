#!/usr/bin/env python3
"""Write one 5 A.M. alarm-clock text to /output/entry.txt.

The joke avoids the usual snooze-button routine. Its engine is the
betrayal by "past you": the person who calmly set the alarm last night
and left present-day you to deal with it. The clock is not apologetic
about that arrangement; it is cheerfully, faintly smugly carrying out
its orders, which gives the line a clear appliance voice.
"""

import os


LINE = (
    "Good morning, past you set me for 5 a.m. and left no apology, "
    "so I will be delivering the consequences with genuine enthusiasm."
)


def validate(line: str) -> str:
    """Return the line only if it satisfies the published gate."""
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if not line.endswith("."):
        raise ValueError("line must end with a period")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    line.encode("utf-8")  # the gate requires UTF-8 text
    return line


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
