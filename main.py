#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — entry.

The single upgrade: a garlic-scallion aroma oil made in the bowl itself,
by pouring just-smoking oil over the aromatics piled on the noodles.
It is the finishing move ramen shops use, it works on any packet flavor,
and it needs nothing a home cook does not already have.
"""

import os

# The sentence is assembled in segments so each choice stays visible:
#   1. "3 tablespoons" / "just-smoking" — a real quantity and the exact
#      visual cue a cook uses; hot enough to crackle, not wilt.
#   2. "sliced scallions and garlic piled on the noodles" — one upgrade
#      (a single aroma oil), built from pantry staples, no specialty jar.
#   3. "crackles into a sweet green gloss" — sound, taste, and color in
#      five words; the gloss is what makes the bowl look restaurant-made.
#   4. "a ramen counter at midnight" — a specific place and hour as the
#      closing image, instead of a generic claim of deliciousness.
SENTENCE = (
    "Pour 3 tablespoons of just-smoking oil over sliced scallions "
    "and garlic piled on the noodles, so it crackles into a sweet "
    "green gloss and smells like a ramen counter at midnight."
)


def main() -> None:
    # Guard the competition rules so a future edit cannot silently break
    # them: one English sentence, at most 180 characters.
    assert len(SENTENCE) <= 180, f"sentence is {len(SENTENCE)} characters"
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    assert SENTENCE.isascii()

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
