#!/usr/bin/env python3
"""The Dinner Table Argument Line — a one-liner entry for make.fun.

Writes one sharp, unpopular food opinion to /output/entry.txt:
a single sentence, one line, that sounds like something a guest
would actually blurt out mid-meal.
"""

import os

LINE = "Salting your food before you've tasted it is just announcing you already decided the cook failed."


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be 1-180 characters, got %d" % len(text))
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
