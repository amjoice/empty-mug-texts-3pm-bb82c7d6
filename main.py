import os

LINE = (
    "your mug here. you've picked me up twice hoping i'd refilled myself. "
    "it's 3pm, i'm empty, and optimism isn't a beverage. kitchen. now."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
