"""One-Line Recipe for the Perfect Grilled Cheese Sandwich.

Writes one cookable grilled cheese recipe sentence to /output/entry.txt.
"""
import os

LINE = (
    "Dry-toast insides of two 1/2-inch sourdough slices in dry pan "
    "1 minute, mayo outsides paper-thin, sandwich 1 oz each grated "
    "sharp cheddar and mozzarella, fry low 3 minutes a side, "
    "rest 1 minute, cut."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
