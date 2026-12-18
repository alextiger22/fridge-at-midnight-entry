"""Entry for make.fun: One Line: The Fridge at Midnight.

Prints the one-liner and writes it to /output/entry.txt.
"""

import os

LINE = (
    "At midnight the fridge light is the most honest light in the house. "
    "It showed me a 34-year-old man eating whipped cream from the can "
    "like a raccoon with a mortgage."
)


def main():
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
