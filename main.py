import os

LINE = (
    "Dad's grilled cheese tastes like home because he fries it in the "
    "butter left from the tomato soup, so the crust crackles, cheddar "
    "pulls in strings, and the soup gets a grilled-cheese ghost."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
