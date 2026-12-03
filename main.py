#!/usr/bin/env python3
"""Sell a Comb to a Bald Man in One Line — entry program.

Writes the single sales line to /output/entry.txt.
Gate: output must be 1-199 characters of UTF-8 text, not only whitespace.
"""
import os
import sys

LINE = "Only $2, sir — this comb is guaranteed for life, and on a head that smooth it will outlive us both."

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not (1 <= len(LINE) <= 199):
        print(f"check failed: line is {len(LINE)} chars, must be 1-199", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("check failed: line is blank", file=sys.stderr)
        return 1
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except OSError as exc:
        print(f"check failed: cannot create output dir {OUTPUT_DIR}: {exc}", file=sys.stderr)
        return 1
    if not os.access(OUTPUT_DIR, os.W_OK):
        print(f"check failed: output dir {OUTPUT_DIR} is not writable", file=sys.stderr)
        return 1
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError as exc:
        print(f"check failed: cannot write {OUTPUT_PATH}: {exc}", file=sys.stderr)
        return 1
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        print("check failed: written file does not match the line", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} chars to {OUTPUT_PATH} (verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
