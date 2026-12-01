#!/usr/bin/env python3
"""Standup Alibi Sprint entry generator.

Writes one short, funny excuse for missing the morning standup to
/output/entry.txt.  The text is a single sentence, concrete, with an
unexpected twist that lands in one breath.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

ENTRY = (
    "My cat walked across my keyboard and sent the standup invite to a "
    "random number in Helsinki, so I spent the meeting apologizing to a "
    "man named Jukka who thought I was his wife."
)


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
