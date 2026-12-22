import os

LINE = "3:12 a.m.: I timed your fan's swing by the wardrobe, then bit the ankle outside the blanket."


def main():
    # Gate: one line, at most 100 characters, naming time, room place, bite spot.
    assert "\n" not in LINE and len(LINE) <= 100, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
