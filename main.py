import os

ENTRY = "Forty years I let your grandfather win at Scrabble, sweetie. Tonight I play WIDOW on a triple and let him do the maths."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
