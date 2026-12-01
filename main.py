#!/usr/bin/env python3
"""Standup Alibi Sprint entry generator.

Writes one short, funny excuse for missing the morning standup to
/output/entry.txt.  The text is a single sentence, concrete, with an
unexpected twist that lands in one breath.
"""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")

ENTRY = (
    "I missed standup because my cat sat on my laptop and I let him, "
    "since he finally found the one key that unlocks the meeting."
)


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
