#!/usr/bin/env python3
"""Start a new English-learning conversation.

Creates ``current_conversation.txt`` in the project root. If that file already
exists and is non-empty, asks whether to delete it and start fresh, or cancel.

Run from the project root:

    python scripts/start_conversation.py
"""

import os
import sys

# Project root is the parent of this script's directory.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CURRENT = os.path.join(ROOT, "current_conversation.txt")

SEED = """\
# English learning conversation.
# Convention: your turns start with "[ME] ", the teacher's questions start
# with "[TEACHER] ". Write freely after the [ME] tag. When you want a follow-up
# question, run the /get-question skill. When you are done, run
# /finish-conversation.

[ME] """


def file_has_content(path):
    """Return True if the file exists and contains non-whitespace text."""
    if not os.path.isfile(path):
        return False
    with open(path, "r", encoding="utf-8") as fh:
        return fh.read().strip() != ""


def main():
    if file_has_content(CURRENT):
        print("current_conversation.txt already exists and is not empty.")
        print("An unfinished conversation may be in progress.")
        choice = input("[d]elete and start fresh / [c]ancel? ").strip().lower()
        if choice != "d":
            print("Cancelled. The existing file was left untouched.")
            return 1
        print("Deleting existing current_conversation.txt ...")

    with open(CURRENT, "w", encoding="utf-8") as fh:
        fh.write(SEED)

    print("Started a new conversation: {}".format(CURRENT))
    print('Open it and write after the "[ME] " line.')
    return 0


if __name__ == "__main__":
    sys.exit(main())
