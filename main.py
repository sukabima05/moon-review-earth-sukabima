"""One Line: The Moon's Review of Earth — entry program."""
import os

ENTRY_TEXT = "I don't change, Earth; you just catch me at different angles, then blame me for your tides and your moods."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
