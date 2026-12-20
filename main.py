"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Angle: the promise made at midnight versus how it is treated in the
morning — set like a resolution, snoozed like fine print. The old
minute-counting / meeting-in-the-shower angle is deliberately absent;
the cold floor supplies the concrete morning detail.
"""

import os

LINE = (
    "You set me at midnight like a New Year's resolution "
    "and snoozed me like terms and conditions. "
    "Get up; the floor is already cold."
)

LIMIT = 139
OLD_ANGLE_WORDS = ("45 minutes", "meeting", "shower", "9:00")


def validate(line: str) -> str:
    """Return the line if it passes the sealed gate, else raise."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, limit is {LIMIT}")
    lowered = line.lower()
    for word in OLD_ANGLE_WORDS:
        if word in lowered:
            raise ValueError(f"old angle phrase still present: {word}")
    return line


def report(line: str) -> str:
    """One-line diagnostic used when checking the entry by hand."""
    return f"{len(line)}/{LIMIT} chars, single line: {line!r}"


def main() -> None:
    entry = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(report(entry))


if __name__ == "__main__":
    main()
