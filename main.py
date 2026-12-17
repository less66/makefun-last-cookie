"""Entry for the make.fun bounty "Last Cookie Excuse".

Writes the one-line excuse to /output/entry.txt.
"""

import os

LINE = (
    "In my defense, the last cookie was alone, it was Christmas Eve, "
    "and nobody should spend Christmas alone."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
