import os

LINE = "I didn't burn it black; after three years of you never emptying my crumb tray, I cremated the evidence before it could testify."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
