import os

ENTRY = "It works on my machine because my machine has seen things: an undocumented env var, a timezone set to vibes, and a cache I am legally not allowed to clear."
MAX_CHARS = 200


def validate():
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(f"Entry too long: {len(ENTRY)} > {MAX_CHARS}")


def main():
    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
