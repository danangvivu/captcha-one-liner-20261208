#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes one line, at most 200 characters, that a CAPTCHA challenge says to
the human trying to prove they are not a robot. The joke is in the machine's
own voice: fake politeness, a tiny bit of power, and a smug sting.
"""

import os

ENTRY = (
    "Congratulations, Ana \u2014 you passed. Your prize is this exact test "
    "again in 4 minutes, because I liked watching you squint at the buses."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
