"""Late Again: one-line excuse entry."""

import os

EXCUSE = (
    "Sorry I'm 11 minutes late — my elevator filled with 40 balloons, and "
    "squeezing past the delivery man felt like ending his career."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
