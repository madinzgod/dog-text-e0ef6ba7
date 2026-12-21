"""Write one dog-to-owner text (<=160 chars) to entry.txt."""

import os

TEXT = (
    "you said back in five at 9:04. it is 9:11. i have aged. "
    "the couch cushion has been notified."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
