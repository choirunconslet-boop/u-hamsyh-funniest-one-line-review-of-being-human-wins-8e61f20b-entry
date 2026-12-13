#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins.

Writes one single-sentence product review of being human, 25 words or
fewer, closing with a star rating, to /output/entry.txt.
"""

import os

LINE = (
    "Five stars for sunsets, minus three for knees that forecast rain "
    "and a brain that replays awkward hellos at 3am \u2014 \u2605\u2605\u2606\u2606\u2606"
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
