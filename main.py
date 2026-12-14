"""Name a tiny holiday for today, 140 characters max.

Craft: an invented name anyone can celebrate today with one coat
pocket -- keep the weirdest receipt, spend the found coin -- and
proof it already happened: the coin bought gum at 8:02.
"""

import os

# Character cap checked: 120 of 140 characters, 122 UTF-8 bytes.
ENTRY = (
    "Happy Pocket Lint Day: empty one coat pocket, keep the "
    "weirdest receipt, spend the found coin — mine bought gum at 8:02."
)


def main() -> None:
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
