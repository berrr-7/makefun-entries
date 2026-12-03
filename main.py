#!/usr/bin/env python3
"""make.fun entry: writes one line to /output/entry.txt."""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
MAX_CHARS = 160

def load_line():
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8", newline="") as f:
        return f.read()

def main():
    line = load_line()
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS}-character limit"
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open("/output/entry.txt", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise ValueError("verification failed: /output/entry.txt does not match entry.txt")

if __name__ == "__main__":
    main()
