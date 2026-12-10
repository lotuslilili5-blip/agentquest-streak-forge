import os

SENTENCE = (
    'Add a "streak forge": seven daily check-ins mint one badge, and each '
    "extra consecutive day adds a rarer visual trait, so checking in daily "
    "visibly builds a scarcer collectible."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
