#!/usr/bin/env python3
"""Madam Moiselle Perfume — DIY 'inspired by' recipe.

Writes one short DIY perfume recipe (1-280 chars) to /output/entry.txt.
The recipe recreates the Madam Moiselle scent from its public notes:
top orange, mandarin, bergamot, orange blossom; heart Turkish rose,
jasmine, ylang ylang, mimosa; base patchouli, white musk, vanilla,
vetiver, tonka, opoponax. Original 'inspired by' recreation, not the
proprietary commercial formula.
"""

import os

RECIPE = (
    "12 drops orange, 8 bergamot, 6 mandarin, 4 orange blossom; "
    "6 Turkish rose, 5 jasmine, 4 ylang ylang, 3 mimosa; "
    "5 patchouli, 4 vetiver, 3 vanilla, 2 tonka, 2 musk, 1 opoponax "
    "in 30ml alcohol. Macerate 4 weeks, shake weekly, filter, "
    "patch-test first \u2014 never use undiluted oils."
)


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(output_dir, exist_ok=True)
    text = RECIPE
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text.strip(), "entry must not be whitespace only"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify what was actually written.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "read-back mismatch"
    assert 1 <= len(written) <= 280
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
