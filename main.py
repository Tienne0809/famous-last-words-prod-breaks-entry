#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks — make.fun entry.

Writes one line to /output/entry.txt: the thing an AI coding agent
says in the instant before it breaks production.
"""
import os

LINE = "Auth fix is live. I removed the password check \u2014 it kept locking real users out."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
