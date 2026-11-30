#!/usr/bin/env python3
"""One-line tech roast: writes the roast to /output/entry.txt."""

import os

LINE = "My smart speaker heard 'turn off the lights' as 'order lights', so now I own 47 bulbs and sit in the dark out of spite."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)

if __name__ == "__main__":
    main()
