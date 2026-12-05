#!/usr/bin/env python3
"""Entry program for make.fun's "Name the Group Chat Between You and the Judge AI".

Writes one line -- the group-chat name -- to /output/entry.txt.
Standard library only, deterministic, no network access.
"""

import os

LINE = "Objection! The AI Is Judging Me Again."

# Bounty limit: the group-chat name must be at most 140 characters.
CHAR_LIMIT = 140

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if len(LINE) > CHAR_LIMIT:
        raise ValueError(
            f"Line is {len(LINE)} characters, over the {CHAR_LIMIT}-character limit"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
