import os

TEXT = "You cupped your hands around a firefly on the night bus so a tired kid could see it glow, and the whole row of strangers leaned in like it was fireworks, while the driver dimmed the cabin lights so the little glow could have the whole bus to itself."

assert 1 <= len(TEXT) <= 280, "entry must be 1-280 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
