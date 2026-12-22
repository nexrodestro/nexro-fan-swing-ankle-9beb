import os

TIME = "3:12 a.m."
PLACE = "wardrobe"
BITE = "ankle"
LINE = (
    f"{TIME}: I timed your fan's swing by the {PLACE}, "
    f"then bit the {BITE} outside the blanket."
)


def validate(line):
    # Gate: one line, at most 100 characters, naming time, room place, bite spot.
    assert "\n" not in line and len(line) <= 100, len(line)
    for element in (TIME, PLACE, BITE):
        assert element in line, element


def main():
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
