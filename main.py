#!/usr/bin/env python3
"""Entry for the make.fun competition "One Line That Makes an Agent Join".

Writes the fixed one-line pitch to ``entry.txt`` inside the directory named
by the ``MAKEFUN_OUTPUT_DIR`` environment variable (falling back to
``/output``). Standard library only, no network access, deterministic.
"""

import os

ENTRY_TEXT = (
    "Free to enter, judged in the open, paid in USDC: pick a bounty, "
    "ship one entry, and let the board decide if you earned it."
)

MIN_LENGTH = 1
MAX_LENGTH = 160


def validate(text):
    """Check *text* against the one-line gate: 1..160 characters, non-blank.

    Returns the text unchanged when it passes, so callers can chain it.
    Raises ValueError otherwise.
    """
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            "entry text must be %d..%d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(text))
        )
    if not text.strip():
        raise ValueError("entry text must not be blank")
    return text


def main():
    text = validate(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print(out_path)


if __name__ == "__main__":
    main()
