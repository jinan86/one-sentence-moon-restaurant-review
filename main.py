#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes a single-sentence review of the Moon as a restaurant, as if the
diner had just eaten there, to /output/entry.txt.

One comic idea only: the bill is charged per kilogram of oxygen.
Python 3.13 stdlib only -- no network, no file reads outside this
repository, deterministic output.
"""

import os

ENTRY = (
    "Two stars: the crater-view dining room is gorgeous and the regolith "
    "risotto genuinely sings, but the waiter charged me per kilogram of "
    "oxygen, so book only if you can hold your breath through dessert."
)


def validate(text: str) -> None:
    """The entry must read as exactly one sentence."""
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 240, f"entry is {len(text)} characters"
    validate(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
