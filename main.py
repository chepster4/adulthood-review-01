#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes one single-line product review of being an adult to
/output/entry.txt (or $MAKEFUN_OUTPUT when set).

Standard library only, no network, deterministic: the same sentence,
byte for byte, on every run.
"""

import os

ENTRY = (
    "Would not recommend: adulthood sold me freedom and shipped "
    "bills, early alarms, and Sunday-night dread."
)


def main() -> None:
    # Self-check the gate before writing: 1-160 chars, <=25 words,
    # one sentence, one line, no links. Fail loudly instead of
    # shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert len(ENTRY.split()) <= 25, "entry must be at most 25 words"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "one sentence"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "single line"
    assert "http" not in ENTRY, "no links"
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
