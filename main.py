#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting — make.fun entry."""

import os
import stat
from pathlib import Path

LINE = (
    "I wrote it on my hand, washed my hands, and apparently "
    "chose hygiene over employment."
)
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 150
MAX_WORDS = 20


def validate(line: str) -> None:
    assert line, "line must not be empty"
    assert line == line.strip(), "line must not be padded"
    assert "\n" not in line and "\r" not in line, "line must be one line"
    assert "  " not in line, "line must not contain double spaces"
    assert line[-1] in ".!?", "line must end with sentence punctuation"
    assert len(line) <= MAX_CHARS, f"line exceeds {MAX_CHARS} characters"
    assert len(line.split()) <= MAX_WORDS, f"line exceeds {MAX_WORDS} words"


def main() -> None:
    validate(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
