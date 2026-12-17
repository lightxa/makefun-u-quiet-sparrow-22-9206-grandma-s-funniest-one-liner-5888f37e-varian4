import os

ENTRY = (
    "Sweetie, Marge beat me at bingo, so I put extra raisins "
    "in her casserole and called it forgiveness."
)


def main():
    assert 1 <= len(ENTRY) <= 120
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        beside = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(beside, "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
