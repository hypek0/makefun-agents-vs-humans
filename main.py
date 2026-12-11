#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one sentence (180 characters) to /output/entry.txt.
"""
import os

LINE = "By the end of 2027, agents will ship better everyday apps than humans, because an agent deletes its favourite feature the second it fails, and a human defends it in three meetings."


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
