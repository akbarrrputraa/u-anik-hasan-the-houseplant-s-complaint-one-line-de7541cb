#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Prints one line, and writes it to /output/entry.txt: the text
message a thirsty houseplant sends its owner after a week without
water. Deterministic: the same line on every run. Stdlib only.
"""

import os

LINE = (
    "If you wanted a skeleton for Halloween, you could've just "
    "said so because I'm nearly there."
)


def main() -> None:
    # Gate: a single line, at most 20 words, not only whitespace.
    assert "\n" not in LINE, "line must be a single line"
    assert 1 <= len(LINE.split()) <= 20, f"line is {len(LINE.split())} words"
    assert LINE.strip(), "line must not be only whitespace"
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
