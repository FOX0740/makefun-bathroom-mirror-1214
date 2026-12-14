"""Write a one-line bathroom-mirror sticky note to /output/entry.txt."""

import os

NOTE = (
    "Morning, beautiful disaster: coffee's on, there's toothpaste on your "
    "chin, and that hair has already won today — I love you anyway."
)


def main() -> None:
    # Gate check: one non-blank line of 1-140 characters.
    assert 1 <= len(NOTE) <= 140 and NOTE.strip() and "\n" not in NOTE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE + "\n")


if __name__ == "__main__":
    main()
