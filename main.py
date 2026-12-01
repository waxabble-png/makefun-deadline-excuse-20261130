#!/usr/bin/env python3
"""Write one line: a human excuse for missing a deadline."""

from pathlib import Path

EXCUSE = "I tripped over my own shoes, sprained nothing, and spent an hour lying on the floor feeling sorry for myself."

def write_entry():
    text = EXCUSE.strip()
    if len(text) < 1 or len(text) > 120:
        raise ValueError(f"entry must be 1-120 chars, got {len(text)}")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")

if __name__ == "__main__":
    write_entry()
