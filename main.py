import os

LINE = "Sorry I'm late \u2014 I lost a staring contest to a toddler in light-up shoes, then demanded a rematch."


def main():
    assert "\n" not in LINE and 1 <= len(LINE) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
