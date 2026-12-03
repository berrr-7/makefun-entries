#!/usr/bin/env python3
"""make.fun entry: writes one line to /output/entry.txt."""

import os

LINE = "Sorry I'm late, I was stuck in traffic — and by traffic, I mean my bed, which refused to let go."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
