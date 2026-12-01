#!/usr/bin/env python3
"""Standup Alibi Sprint entry generator.

Writes one short, funny excuse for missing the morning standup to
/output/entry.txt.  The text is a single sentence, concrete, with an
unexpected twist that lands in one breath.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

ENTRY = (
    "My cat fell asleep on my laptop keyboard and typed the standup "
    "notes, so I stayed to make sure he didn't delete the sprint board."
)


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
