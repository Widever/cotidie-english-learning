#!/usr/bin/env python3
"""Archive the current conversation into a dated folder.

Deterministic part of the "finish conversation" procedure:

  * creates ``conversations/conversation-DD-MM-YYYY-HH/``
  * copies ``current_conversation.txt`` into it as ``conversation.txt``
  * prints the created folder path on stdout (the last printed line)

It does NOT generate the review files and does NOT delete
``current_conversation.txt`` -- the /finish-conversation skill does those steps
after the reviews have been written successfully.

Run from the project root:

    python scripts/finish_conversation.py
"""

import os
import shutil
import sys
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CURRENT = os.path.join(ROOT, "current_conversation.txt")
CONVERSATIONS = os.path.join(ROOT, "conversations")


def file_has_content(path):
    if not os.path.isfile(path):
        return False
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read().strip() != ""


def unique_folder():
    """Pick a non-colliding folder path for the current timestamp."""
    base = datetime.now().strftime("conversation-%d-%m-%Y-%H")
    candidate = os.path.join(CONVERSATIONS, base)
    if not os.path.exists(candidate):
        return candidate
    # Two finishes within the same hour: disambiguate with minutes, then a
    # numeric suffix if even that collides.
    minute = datetime.now().strftime("%M")
    candidate = os.path.join(CONVERSATIONS, "{}-{}".format(base, minute))
    suffix = 2
    while os.path.exists(candidate):
        candidate = os.path.join(
            CONVERSATIONS, "{}-{}-{}".format(base, minute, suffix)
        )
        suffix += 1
    return candidate


def main():
    if not file_has_content(CURRENT):
        print("ERROR: current_conversation.txt is missing or empty.")
        print("Nothing to finish. Start a conversation first.")
        return 1

    os.makedirs(CONVERSATIONS, exist_ok=True)
    folder = unique_folder()
    os.makedirs(folder)

    shutil.copyfile(CURRENT, os.path.join(folder, "conversation.txt"))

    print("Archived conversation to:")
    # Final line = the folder path, so the skill can read it programmatically.
    print(folder)
    return 0


if __name__ == "__main__":
    sys.exit(main())
