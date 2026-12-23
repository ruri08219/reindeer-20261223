#!/usr/bin/env python3
"""Write Santa's backup reindeer one-liner to /output/entry.txt."""
import os

LINE = (
    "Santa's backup reindeer is Plan Bambi \u2014 grown up, antlers out, "
    "still flinching at hunters, flying anyway."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
