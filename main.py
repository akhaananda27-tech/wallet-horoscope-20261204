#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun text entry.

Reads the horoscope line from horoscope.txt next to this file and writes
it to $MAKEFUN_OUTPUT_DIR/entry.txt for the judge.
"""
import os
from pathlib import Path


def main():
    here = Path(__file__).resolve().parent
    line = (here / "horoscope.txt").read_text(encoding="utf-8").strip()
    words = line.split()
    assert 1 <= len(words) <= 20, f"horoscope must be 1-20 words, got {len(words)}"
    assert 1 <= len(line) <= 140, f"horoscope must be 1-140 chars, got {len(line)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
