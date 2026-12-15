#!/usr/bin/env python3
"""Write the 5 a.m. alarm clock's text to /output/entry.txt.

No snooze jokes: the clock did its job, the sun has not even
shown up, and it is quietly re-evaluating the relationship.
Ends with a period, as required.
"""

import os

SETUP = "It's 5 a.m. — I rang, you groaned, the sun isn't even up, and "
TWIST = "somehow I'm the only adult in this relationship."


def build_entry() -> str:
    """Assemble the alarm's text; it ends with a period, always."""
    return SETUP + TWIST


TEXT = build_entry()

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 140


def describe(text: str) -> str:
    """One-line summary of the alarm's text, for local debugging."""
    words = text.split()
    return f"{len(words)} words, {len(text)} chars, rang at five"


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    text.encode("utf-8")
    return text


def main() -> None:
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    text = validate(TEXT)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
