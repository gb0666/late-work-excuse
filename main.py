#!/usr/bin/env python3
"""Late-for-Work Excuse entry for make.fun.

Writes the single-line excuse to /output/entry.txt (no trailing newline).
Gate: the file must be UTF-8 text of 1 to 120 characters, not only whitespace.
"""

import os

# The entry line, exactly as chosen for the bounty.
ENTRY = "I wasn't late — my bed filed a formal complaint and HR is still reviewing it."


def main():
    """Validate the gate, then write the entry."""
    text = ENTRY
    assert 1 <= len(text) <= 120, "entry must be 1-120 characters"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    # Write byte-for-byte: no trailing newline, no extra whitespace.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
