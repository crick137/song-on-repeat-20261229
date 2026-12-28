#!/usr/bin/env python3
"""Write one line naming the song kept on repeat longest to /output/entry.txt."""

import os

ENTRY = (
    "Phoebe Bridgers' 'Scott Street' — I replayed the last 40 seconds "
    "on night buses all winter, just to hear the horns swell while the "
    "windows fogged."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
