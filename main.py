#!/usr/bin/env python3
"""Entry for the make.fun "Viral AI One-Line Jokes" bounty.

Writes one original one-line joke to /output/entry.txt (or the
directory named by MAKEFUN_OUTPUT_DIR) after validating it against
the competition gate: 1-280 characters, a single line, no
leading or trailing whitespace.
"""

import os
import sys

JOKE = "My AI wrote me a love letter and signed it 'Best regards'."

MAX_LENGTH = 280


def validate(joke: str) -> None:
    if not joke.strip():
        raise ValueError("entry is empty or only whitespace")
    if joke != joke.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in joke or "\r" in joke:
        raise ValueError("entry must be a single line")
    if len(joke) < 1:
        raise ValueError("entry must be at least 1 character")
    if len(joke) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(joke)} characters, over the {MAX_LENGTH} limit"
        )


def main() -> int:
    validate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    # Read back and confirm the file holds exactly the validated joke.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != JOKE:
        raise ValueError("written entry does not match the validated joke")
    print(f"Wrote {len(JOKE)} characters to {path}: {JOKE!r}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
