"""One Word From Your Ex: write the chosen word to /output/entry.txt."""

import os

ENTRY = "Leftovers"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
