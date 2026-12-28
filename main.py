#!/usr/bin/env python3
"""Write one line naming the song kept on repeat longest to /output/entry.txt."""

import os
import tempfile

ENTRY = (
    "Phoebe Bridgers' 'Scott Street' — all winter I looped only the last "
    "40 seconds on the night bus home, waiting for the horns to swell as "
    "my breath fogged the window."
)


def validate(entry: str) -> None:
    if not entry.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY)

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    # Atomic-ish write: complete a temp file in the same directory, fix its
    # mode, then rename over the target so readers never see a partial line.
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except FileNotFoundError:
            pass
        raise
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
