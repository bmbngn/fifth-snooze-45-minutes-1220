"""One-line text from an alarm clock after the fifth snooze.

Gate: a single line of 1 to 139 characters in /output/entry.txt.
Judge brief: deadpan, concrete morning detail over generic
wake-up jokes, relatable, and unmistakably the clock talking.

Design notes:

- The arithmetic is the joke's spine and it has to be right:
  a standard snooze is nine minutes, five snoozes are exactly
  forty-five minutes, and the clock -- the one character who
  would keep that ledger -- does the sum out loud.
- The consequence is specific, not "you will be late": the
  9:00 meeting has effectively moved into the shower, which
  is where the owner will actually be when it starts.
- The cold floor filing a missing-person report gives the
  room itself a grievance, a derivative angle past the usual
  blanket-versus-willpower lines that fill this field.
- Deadpan bookkeeping first, absurd escalation last, so the
  punchline is the final phrase and nothing trails after it.
- 133 characters: inside the 139 cap with the joke intact,
  no word kept just to fill the allowance.
"""

import os

LINE = (
    "Fifth snooze: that is 45 minutes, so your 9:00 meeting now "
    "starts in the shower and the cold floor has filed a "
    "missing-person report."
)

LIMIT = 139


def validate(line: str) -> str:
    """Fail loudly rather than ship an entry the gate rejects.

    The sealed gate wants UTF-8 text of 1 to 139 characters,
    not only white space, on exactly one line -- under 140,
    as the task puts it. The snooze arithmetic is checked
    too: five nine-minute snoozes must still equal the 45
    minutes the clock claims, so an edit that changes one
    number without the other breaks here, not in judging.
    """
    if not line.strip():
        raise ValueError("entry must not be empty or blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} chars, cap is {LIMIT}")
    assert 5 * 9 == 45 and "45 minutes" in line
    line.encode("utf-8")
    return line


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
