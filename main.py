"""Write one dog-to-owner text (<=160 chars) to entry.txt."""

import os

TEXT = (
    "come home. the cat is in your chair like she pays rent and "
    "honestly her confidence is starting to work on me."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
