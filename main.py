"""The 3-Minute Barista Cold Brew Concentrate Formula — make.fun text entry.

Prints the entry line and also writes the exact same text to
/output/entry.txt, which is where the grader reads it.
"""

# Construction notes:
# - Every number earns its place: 60 g / 360 g states the 1:6 ratio twice,
#   so a reader can scale it without doing arithmetic.
# - The steps run in brew order (grind, water, stir, steep, filter, serve),
#   and the one non-obvious trick is saved for the final "Secret:" beat.

import os

ENTRY = (
    "60 g coarse-ground coffee, 360 g cold water (1:6). Stir, steep 16 h "
    "in the fridge, filter twice. Serve 1:1 over ice. Secret: a 30-second "
    "hot bloom kills the bitterness."
)

OUTPUT_PATH = "/output/entry.txt"


def char_count():
    """Return the entry length, for a quick self-check against the cap."""
    return len(ENTRY)


def write_entry(path=OUTPUT_PATH):
    """Write ENTRY to path, creating the directory; tolerate OSError."""
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        # Local runs may not have a writable /output; printing still counts.
        pass


def main():
    print(ENTRY)
    write_entry()


if __name__ == "__main__":
    main()
