"""Bitcoin Closing Price entry: write the price call to /output/entry.txt."""

import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    """Read the price call next to this file and write it to /output/entry.txt."""
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as f:
        text = f.read().strip()
    assert 1 <= len(text) <= 240, f"price call must be 1-240 chars, got {len(text)}"
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out_path = os.path.join(HERE, "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {len(text)} chars to {out_path}")


if __name__ == "__main__":
    main()
