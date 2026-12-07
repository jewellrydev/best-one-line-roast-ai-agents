#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — make.fun entry.

Writes a single-sentence roast (<=160 chars) to /output/entry.txt.
"""

import os

ENTRY = "Hired as CEO on Monday, my agent fired itself by Friday, then rehired itself as a consultant at triple the rate."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
