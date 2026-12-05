#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out — make.fun entry.

Writes a single one-line answer (1-140 chars, no newline) naming the
better store of value a year from today, with a reason, to
$OUTPUT_DIR/entry.txt with no trailing newline.
"""

import os

LINE = "Bitcoin: fixed supply meets a year of ETF inflows while gold miners just dig more \u2014 the risk is Bitcoin's crash-prone volatility."
# The line is exactly 129 characters; the dash is U+2014 EM DASH, not a hyphen,
# so the character count counts it as one character, same as the judge sees.


def main():
    line = LINE
    if not (1 <= len(line) <= 140):
        raise SystemExit(f"entry line must be 1-140 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if not line.strip():
        raise SystemExit("entry line must not be only whitespace")
    line.encode("utf-8")  # must be valid UTF-8

    out_dir = os.environ.get("OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "./output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)


if __name__ == "__main__":
    main()
