#!/usr/bin/env python3
"""One-Line Language Roast entry.

Writes a single roast line (<=160 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Pure Python standard library only.
"""

import os
import sys

LINE = "JavaScript: `typeof null` is 'object', and the language has been gaslighting you about it since 1995"

MAX_CHARS = 160


def main() -> int:
    line = LINE
    if not line or not line.strip():
        print("error: roast line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: roast line must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"error: roast line is {len(line)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    line.encode("utf-8")  # gate: must be valid UTF-8
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
