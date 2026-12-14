import os

# Polish pass: kept the dying wish, made the sandwich count sting more.
LINE = (
    "Three percent left, and you spent me on 400 photos of one sandwich. "
    "Tell the group chat I died doing what you loved."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
