import os

LINE = (
    "At 99% magician Rosa waved her wand at 9; "
    "Dave gasped, and the router vanished."
)


def main():
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
