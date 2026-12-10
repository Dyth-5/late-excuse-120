import os

TEXT = (
    "Sorry I'm late — my alarm and I had a disagreement, and it "
    "chose violence: snooze."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
