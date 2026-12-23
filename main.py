"""Santa's excuse: the twins swapped stockings at midnight."""

import os

ENTRY = (
    "The twins swapped stockings at midnight, so Mia got the train set, "
    "Noah got the tiara, and both are already telling the elves "
    "it was perfect."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must fit the 200-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
