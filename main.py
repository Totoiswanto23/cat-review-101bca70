"""Your Cat's One-Line Review of Your Life Choices.

Writes the one-line cat review entry to /output/entry.txt
and prints it to stdout.
"""

import os

ENTRY = "Two stars: he works all day to afford food I refuse, then brags about a promotion that buys neither sunbeam nor nap."

OUTPUT_PATH = "/output/entry.txt"


# The entry must stay exactly one line: the bounty asks for a
# one-line review, so any newline or out-of-range length is a bug.
def validate_entry(entry: str) -> None:
    """Validate the entry: a single line, 1-140 characters, no newline."""
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line (no newline characters)")
    if not 1 <= len(entry) <= 140:
        raise ValueError(
            f"entry must be 1-140 characters, got {len(entry)}"
        )


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
