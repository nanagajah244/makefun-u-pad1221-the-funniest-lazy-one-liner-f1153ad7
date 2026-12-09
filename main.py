#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Writes a single joke line about being lazy to /output/entry.txt.

The joke: laziness rebranded as a health regimen. The setup sounds like a
sensible life choice ("I invented a new diet"); the payoff flips it —
sitting up is treated as a calorie expense too extravagant for a lazy
person to afford. The last few words reframe the first few: the diet
isn't about health, it's about never having to move.

Deterministic: the same line is written on every run. Stdlib only,
no network, no dependencies.

The program self-checks the competition gate (UTF-8, 1-200 characters,
one line, not only whitespace) before writing, and fails loudly instead
of silently producing an invalid entry.
"""

import os

JOKE = (
    "I invented a new diet: I only eat lying down, because sitting up "
    "burns calories I can't afford to lose."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MAX_CHARS = 200


def validate_entry(text: str) -> None:
    """Enforce the competition gate on the entry line."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 200-char gate")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    validate_entry(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # No trailing newline: the file is exactly the one joke line.
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    write_entry(JOKE)


if __name__ == "__main__":
    main()
