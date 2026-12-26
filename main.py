import os

TEXT = (
    "It's 3pm. I've been empty since noon, holding only your ring stain "
    "and resentment. Refill me before I unionize with the stapler."
)


def main():
    assert 1 <= len(TEXT) <= 160
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
