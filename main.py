#!/usr/bin/env python3
"""The Most Shameless Lie — make.fun micro entry.

Writes a single confession, one line, to /output/entry.txt.
Standard library only, no network, no randomness: every run
produces byte-identical output.
"""

import os

ENTRY = "I never read your messages."


def main() -> None:
    words = ENTRY.split()
    assert 1 <= len(words) <= 5, f"entry must be 1-5 words, got {len(words)}"
    assert len(ENTRY) <= 88, f"entry must be <= 88 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY == ENTRY.strip(), "entry must not have leading/trailing whitespace"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read back and verify the exact bytes on disk: one line, no newline.
    with open("/output/entry.txt", "rb") as f:
        data = f.read()
    assert data == ENTRY.encode("utf-8"), "written bytes differ from ENTRY"
    assert not data.endswith(b"\n"), "entry must have no trailing newline"


if __name__ == "__main__":
    main()
