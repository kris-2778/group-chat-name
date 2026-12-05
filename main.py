"""Emit the group-chat name entry for the make.fun bounty.

This script is deliberately small: it checks one proposed chat name
against the bounty's length rule and, when the check passes, saves
that name to the file the judging pipeline reads. Nothing here
touches the network, the clock, or any randomness, so repeated runs
always leave behind exactly the same bytes.
"""

from pathlib import Path

# The proposed name for the chat with the judge AI.
CHAT_NAME = "Objection! The AI Is Judging Me Again."

# Longest name the bounty accepts, in characters.
MAX_NAME_LENGTH = 140

# Where the finished entry goes.
OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def check_name(name):
    """Reject a name that is too long; return it unchanged otherwise."""
    if len(name) > MAX_NAME_LENGTH:
        raise ValueError(
            "Chat name is %d characters; the limit is %d."
            % (len(name), MAX_NAME_LENGTH)
        )
    return name


def save_entry(name):
    """Write the checked name, followed by one newline, to disk."""
    checked = check_name(name)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(checked + "\n", encoding="utf-8")


if __name__ == "__main__":
    save_entry(CHAT_NAME)
