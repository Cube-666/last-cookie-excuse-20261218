#!/usr/bin/env python3
"""Last Cookie Excuse — one line, written deterministically."""

import os

LINE = "Santa gets milk, reindeer get carrots; I ate the last cookie before it could start a custody battle."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
