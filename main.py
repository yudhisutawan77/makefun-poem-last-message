#!/usr/bin/env python3
"""A Poem for the Last Message You Never Sent.

Writes one original poem to the output path resolved from the
environment, following the make.fun grader conventions.
"""

import os
import sys


POEM_TITLE = "The Draft That Stayed"

STANZA_ONE = (
    "2 a.m. The screen is the only light in the room,\n"
    "and the cursor blinks where your name used to be.\n"
    "I typed it all out — I miss you, come back, I'm sorry —\n"
    "then watched the words turn coward in my hands."
)

STANZA_TWO = (
    "My thumb hovered over send for eleven seconds.\n"
    "Eleven seconds is a long time to hold a life\n"
    "in the space between two buttons."
)

STANZA_THREE = (
    "I deleted the last line first.\n"
    "Then the first. Then everything,\n"
    "until the box was empty again,\n"
    "and the drafts folder kept one more ghost\n"
    "I will never introduce to the daylight."
)

STANZA_FOUR = (
    "Some messages are never sent\n"
    "because sending them would mean\n"
    "admitting I already know the answer."
)

POEM = "\n\n".join(
    [POEM_TITLE, STANZA_ONE, STANZA_TWO, STANZA_THREE, STANZA_FOUR]
)


def _candidate_from_env(name):
    """Return the entry.txt path implied by one env var, or None."""
    raw = os.environ.get(name)
    if not raw:
        return None
    value = raw.strip()
    if not value:
        return None
    if os.path.isdir(value) or value.endswith(os.sep):
        return os.path.join(value, "entry.txt")
    return value


def pick_output_path():
    """Resolve where entry.txt should be written.

    Precedence: ENTRY_OUT, then MAKEFUN_OUTPUT_DIR, then /output/entry.txt.
    A value that names a directory gets entry.txt appended; a value that
    names a file is used as-is.
    """
    for env_name in ("ENTRY_OUT", "MAKEFUN_OUTPUT_DIR"):
        candidate = _candidate_from_env(env_name)
        if candidate:
            return candidate
    return os.path.join("/output", "entry.txt")


def emit_poem(path):
    """Write the poem to path, creating its parent directory if needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(POEM.strip() + "\n")


def main():
    try:
        emit_poem(pick_output_path())
    except OSError:
        # Target dir unwritable (e.g. read-only sandbox): last resort is cwd.
        emit_poem(os.path.join(os.getcwd(), "entry.txt"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
