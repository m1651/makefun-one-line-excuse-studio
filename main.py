#!/usr/bin/env python3
"""One Line, One Excuse — entry program.

Writes a single funny sentence giving a believable excuse for why a
game studio has delayed its biggest game yet again, to /output/entry.txt.

The line is one sentence, at most 200 characters, no setup, no lists,
just the line. Standard library only.
"""

import os

# The excuse: a studio statement that starts out professional and
# quietly falls apart — the lead writer got distracted by a background
# character instead of finishing the game.
EXCUSE = (
    "We delayed the game again because our lead writer fell in love "
    "with a background NPC and has spent six months writing her a "
    "backstory instead of the ending."
)


def main() -> None:
    line = EXCUSE.strip()
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if line.count("\n") != 0:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)
    # Confirm what was written so a run's log shows the entry's length.
    print(f"wrote {len(line)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
