#!/usr/bin/env python3
"""make.fun entry: writes one line to /output/entry.txt."""

import os

LINE = "It's not sunscreen — it's a daylight pass. One bottle, and brunch is finally back on your calendar."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
