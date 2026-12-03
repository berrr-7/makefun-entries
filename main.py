#!/usr/bin/env python3
"""make.fun entry: writes one line to /output/entry.txt."""

import os

LINE = "Adulthood is realising nobody's going to tell you what to do — and somehow, that's the worst part."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
