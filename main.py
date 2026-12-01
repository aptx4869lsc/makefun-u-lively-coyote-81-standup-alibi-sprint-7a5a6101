#!/usr/bin/env python3
"""Standup Alibi Sprint entry generator.

Writes one short, funny excuse for missing the morning standup to
/output/entry.txt.  The text is a single sentence, concrete, with an
unexpected twist that lands in one breath.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

ENTRY = (
    "I missed standup because my cat sat on my laptop and typed "
    "\"standup is cancelled\" into the calendar invite, so now I "
    "have to attend the meeting my cat scheduled instead."
)


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
