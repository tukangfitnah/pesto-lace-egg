#!/usr/bin/env python3
"""Write the one-egg breakfast line to /output/entry.txt.

One smart addition only: a heaped spoon of pesto replaces the
cooking oil, so the egg fries in basil-garlic oil and picks up
lacy crisp edges while the yolk stays molten.
"""

import os

# Intent: pesto is the single upgrade; spooning its green oil over
# the whites is the technique that crisps the edges without flipping,
# so the yolk stays molten -- craving first, then simplicity.
LINE = (
    "Fry it in a heaped spoon of pesto instead of oil, spooning the "
    "green oil over the whites: lacy crisp edges, molten yolk, "
    "basil-garlic punch in 90 seconds."
)


def main() -> None:
    if not 1 <= len(LINE) < 180 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line must be one line under 180 characters")
    if "http" in LINE or "#" in LINE:
        raise ValueError("entry line must have no URLs or hashtags")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
