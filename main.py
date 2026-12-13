import os

ENTRY = (
    "$49,180 Fri Dec 18: CME specs flipped net short by Dec 8, but spot ETFs "
    "drew $571M Dec 7-11 after 6 outflow weeks; crowded shorts cover into "
    "quad-witching."
)


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text + "\n")


if __name__ == "__main__":
    main()
