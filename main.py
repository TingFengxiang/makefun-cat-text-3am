import os

ENTRY = "3:04 a.m. update: I can see the bottom of my bowl. This is not a drill. Also your foot moved, so I must attack it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
