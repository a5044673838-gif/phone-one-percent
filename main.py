#!/usr/bin/env python3
"""Write the phone's one-line excuse for dying at 1% battery."""

import os

LINE = (
    "One percent, one deal: plug me in and I'll forget every 3 a.m. "
    "search; don't, and your 6 a.m. alarm gets buried with me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(f"{LINE} ({len(LINE)} characters) -> {path}")


if __name__ == "__main__":
    main()
