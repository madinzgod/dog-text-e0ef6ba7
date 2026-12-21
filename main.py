"""Write one dog-to-owner text (<=160 chars) to entry.txt."""

import os

TEXT = (
    "update: vacuum defeated. mailman repelled. your sandwich is "
    "gone. let's focus on the two wins."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
