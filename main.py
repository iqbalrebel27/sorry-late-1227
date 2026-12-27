"""Sorry I'm Late: one-line excuse, <=160 chars, no links or handles."""

import os

ENTRY = "sorry, i replied in my head at 12:40, then my sister asked why i was nodding at my soup, and i had to defend a conversation nobody else could hear"


assert len(ENTRY) <= 160 and "http" not in ENTRY and "@" not in ENTRY
assert "\n" not in ENTRY


def main():
    # Judge reads $MAKEFUN_OUTPUT_DIR/entry.txt; fall back to /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
