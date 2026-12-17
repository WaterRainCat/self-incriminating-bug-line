#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line to the output file."""

import os
import sys

LINE = (
    "App deleted my entire photo album when I pressed 'Delete Album' "
    "just to check if it would ask 'Are you sure?'"
)


def main() -> int:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")

    with open(output_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    lines = written.splitlines()
    assert len(lines) == 1, "entry must be a single line"
    assert 1 <= len(lines[0]) <= 190, "entry must be 1-190 characters"
    assert lines[0].strip(), "entry must not be only whitespace"
    print(lines[0])
    print(f"({len(lines[0])} characters -> {output_path})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
