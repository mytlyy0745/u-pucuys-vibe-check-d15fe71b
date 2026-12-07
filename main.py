#!/usr/bin/env python3
"""Vibe Check entry: write one line naming the vibe my codebase gives off.

Deterministic: every run writes the exact same bytes to /output/entry.txt.
"""

import os

ENTRY = "My codebase smells like a hoarder's thrift store: every function kept just in case, nothing thrown out since 2021."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
