#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes one single-line excuse (1-200 chars) to /output/entry.txt.

The joke: a recursive meeting - the narrator is trapped in the meeting
held before this one, whose whole purpose is deciding whether this
meeting should exist at all. Relatable office truth, sharp turn,
no stock wifi/cat/dentist excuse.
"""

import os

ENTRY = "Sorry, I'm trapped in the meeting before this one \u2014 the one deciding whether this meeting should exist."


def main() -> None:
    # Gate pre-check: the sealed scorer requires 1-200 UTF-8 chars,
    # a single line, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside 1-200"
    assert ENTRY.strip(), "entry is only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
