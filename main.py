#!/usr/bin/env python3
"""One-Line Language Roast entry.

Writes a single roast line (<=160 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Pure Python standard library only.
"""

import os
import sys

LINE = "JavaScript: `typeof null` is 'object', and the language has been gaslighting you about it since 1995"

MAX_CHARS = 160


def validate(line: str) -> list:
    """Return a list of gate failures; empty means the line is valid."""
    errors = []
    if not line or not line.strip():
        errors.append("roast line is empty")
    if line != line.strip():
        errors.append("roast line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        errors.append("roast line must be a single line")
    if len(line) > MAX_CHARS:
        errors.append(f"roast line is {len(line)} chars, over the {MAX_CHARS} limit")
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        errors.append("roast line is not valid UTF-8")
    return errors


def main() -> int:
    errors = validate(LINE)
    if errors:
        for err in errors:
            print(f"error: {err}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory {out_dir!r}: {exc}",
              file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    try:
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
    except OSError as exc:
        print(f"error: cannot write {path!r}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
