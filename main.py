"""The Funniest 2030 Prediction in One Line.

A plausible, wholesome headline: smart fridge versus
grandma's handwritten list. Cap: 160 characters.
"""

import os

headline = (
    "2030: Your fridge will order milk, judge your leftovers, and "
    "still lose to Grandma's handwritten shopping list."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(headline)


if __name__ == "__main__":
    main()
