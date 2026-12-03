#!/usr/bin/env python3
"""make.fun entry: writes one line to /output/entry.txt."""

import os

LINE = "I got watered YESTERDAY and I'm already wilting — do you even love me, or am I just furniture with abandonment issues?"

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
