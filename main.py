#!/usr/bin/env python3
"""Write the entry line for the make.fun 'The Funniest Deadline Excuse' bounty.

One line, at most 120 characters: the funniest excuse a human gives for
missing a deadline. Deterministic: no randomness, no network, no file reads.
"""

import os

EXCUSE = "I tripped over my own shoes, sprained nothing, and spent an hour lying on the floor feeling sorry for myself."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)

if __name__ == "__main__":
    main()
