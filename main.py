import os

SENTENCE = (
    "Add a monthly stamp card to each profile: every daily check-in earns "
    "a stamp, five stamps unlock that month's badge to mint, and filling "
    "the whole card upgrades it with a rarer trait."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
