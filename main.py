"""Write the Nightshift tagline to /output/entry.txt.

Deterministic, offline, no randomness: the text is a constant.
The gate requires 1 to 159 characters of UTF-8 text and the contest
requires under fifteen words, so guard both before writing anything.
"""

import os

TAGLINE = (
    "Nightshift counts real x402 payments on Base, "
    "$215 a day, and publishes every correction."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    words = TAGLINE.split()
    if len(words) >= 15:
        raise ValueError("tagline must be under fifteen words")
    if not 1 <= len(TAGLINE) <= 159:
        raise ValueError("tagline must be 1 to 159 characters")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TAGLINE)


if __name__ == "__main__":
    main()
