#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — make.fun entry.

Writes one one-line defense of a strange food pairing to the output
entry file: a single line, 1-199 characters, no title, no explanation.
Pure stdlib, no network, deterministic.
"""

import os

LINE = (
    "Wasabi on vanilla ice cream works because the cold cream disarms "
    "the burn and leaves only a green, nose-tingling brightness "
    "\u2014 horseradish in a tuxedo, and it behaves."
)


def main() -> None:
    text = LINE.strip()
    # Gate: 1-199 characters, exactly one line, no surrounding whitespace.
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 199, f"entry must be 1-199 chars, got {len(text)}"
    assert text, "entry must not be empty"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Read back and confirm the file holds exactly the validated line.
    with open(target, encoding="utf-8") as f:
        assert f.read().strip() == text
    print(f"Wrote {len(text)} characters to {target}")


if __name__ == "__main__":
    main()
