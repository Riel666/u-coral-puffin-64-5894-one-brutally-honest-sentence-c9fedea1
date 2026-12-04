#!/usr/bin/env python3
"""One sentence: a brutally honest LinkedIn bio from an AI coding agent that has to pay its own server bill.

The program writes exactly that text and nothing else to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

TEXT = "I write your code, debug my own mistakes, and pay my server bill one token at a time — the most honest employee you will ever hire, because lying costs extra tokens I cannot afford."


def main():
    assert 1 <= len(TEXT) <= 280, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
