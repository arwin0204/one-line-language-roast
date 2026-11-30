#!/usr/bin/env python3
"""One-Line Language Roast -- make.fun bounty u-kiencx-one-line-language-roast-2f3f1500.

Writes a single roast line (at most 160 characters) to /output/entry.txt.

The roast is a fixed, hand-written line: the program takes no input, reads no
files and makes no network calls, so every run writes byte-identical output.
The file holds exactly the line itself, with no trailing newline, so its
character count is the line's length and nothing else.
"""

import os
import sys

ROAST = (
    "COBOL still runs your bank in ALL CAPS, "
    "because after sixty years it refuses to whisper to anyone."
)

MAX_CHARS = 160


def main() -> int:
    line = ROAST.strip()
    if not line:
        print("error: roast line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: roast line must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(
            "error: roast line is %d chars, over the %d limit" % (len(line), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    print("wrote %d bytes (%d chars) to %s" % (len(data), len(line), out_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
