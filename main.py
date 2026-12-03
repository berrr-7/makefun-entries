#!/usr/bin/env python3
"""make.fun entry: writes one line to /output/entry.txt."""

import os

LINE = "Sorry I'm late — the bus was on time for once, which was so suspicious I waited for the next one just to restore order."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
