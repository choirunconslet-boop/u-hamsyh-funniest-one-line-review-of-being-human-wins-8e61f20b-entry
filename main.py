#!/usr/bin/env python3
"""Funniest One-Line Review of Being Human Wins.

Writes one single-sentence product review of being human, 25 words or
fewer, closing with a star rating, to /output/entry.txt.
"""

import os

# Gate from the brief: one sentence, at most 25 words, star rating last.
MAX_WORDS = 25

# The review itself: praise first, then the bodily fine print, then stars.
LINE = (
    "Five stars for sunsets, minus three for knees that forecast rain "
    "and a brain that replays awkward hellos at 3am \u2014 \u2605\u2605\u2606\u2606\u2606"
)


def check_line(line):
    """Fail loudly if the line ever drifts outside the brief's gate."""
    words = line.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"expected 1-{MAX_WORDS} words, got {len(words)}")
    if "\n" in line:
        raise ValueError("review must stay on one line")
    return len(words)


def main():
    check_line(LINE)  # word-count / one-line gate, see MAX_WORDS above
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
