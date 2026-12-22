"""Houseplant Performance Review: writes the plant's one-line annual review."""

LINE = (
    "Rating: Not ready for a second plant. In Q3 you watered me with an "
    "ice cube, called it a system, and left for nine days; I have "
    "documented everything in yellow."
)


def main() -> None:
    with open("entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
