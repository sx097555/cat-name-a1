#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes the cat's name and the story behind it to /output/entry.txt.
The line is a single sentence, within the 1-280 character gate.

Why this line: it gives a real name and a real rescue story in one
breath -- found under the stairwell at 3 a.m., tiny, filthy, already
yelling orders at all six floors -- and the punch lands on the last
clause: the name was a promotion, not a joke. You can see this exact
cat: small, loud, and already in charge of the building.
"""

import os

ENTRY = "Chairman Meow, because we found him under the stairwell at 3 a.m., tiny, filthy, and already yelling orders at all six floors \u2014 the name was a promotion, not a joke."

# The competition gate: /output/entry.txt must be 1-280 characters.
assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} characters, outside 1-280"
assert "\n" not in ENTRY, "entry must be a single line"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")

if __name__ == "__main__":
    main()
