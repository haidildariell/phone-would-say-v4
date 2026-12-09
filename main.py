"""The Funniest Thing Your Phone Would Say — v4 entry.

Concept: the phone speaks in the first person as an overworked servant.
It lists three burdens it carries for its owner — 4am alarms, 200 unread
emails, and the photo of an ex the owner swore was deleted — then lands
the joke on its pay: one cracked corner. The setup piles up invisible
labour; the payoff is a small, visible, physical wound, which is exactly
how a phone would measure being underpaid.
"""

import os

ENTRY = (
    "I carry your 4am alarms, your 200 unread emails, and the photo of "
    "your ex you swore you deleted, and my only pay is one cracked corner."
)

MAX_LENGTH = 200


def validate(text):
    """Check the entry fits the competition gate: 1-200 chars, one line."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_LENGTH:
        raise ValueError("entry exceeds %d characters" % MAX_LENGTH)
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def resolve_output_path():
    """Return the entry.txt path from the environment, creating the dir."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    return os.path.join(output_dir, "entry.txt")


def main():
    text = validate(ENTRY)
    path = resolve_output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
