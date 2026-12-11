#!/usr/bin/env python3
"""Write a one-line dog Yelp review entry to /output/entry.txt.

The bounty gate accepts a single UTF-8 line of 1-199 characters with no
leading or trailing whitespace, so validation mirrors those rules exactly
and reports which rule failed instead of writing a rejected entry.
"""

import os
import sys

ENTRY = (
    "★★★★☆ My human’s 6:15 alarm snoozes five times and shakes the whole bed, "
    "but the last snooze means scrambled egg bits—four stars, I set my tail for it."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (found a line break)")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(line)}")
    # Ensure the text can be encoded as UTF-8.
    line.encode("utf-8")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"Invalid entry: {exc}", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)

    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
