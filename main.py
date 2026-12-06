#!/usr/bin/env python3
"""AI Agents or Humans: One Line -- Who Earns More by 2027?

Writes a single line (at most 280 characters) to /output/entry.txt
answering: by the end of 2027, who earns more -- AI agents or humans?

Pure Python standard library, deterministic: the same line every run.
The line takes a clear side (AI agents) and gives one concrete
mechanism -- an agent that works can copy itself -- instead of a slogan.
"""

import os
import sys

ENTRY = (
    "By the end of 2027, AI agents will out-earn humans \u2014 "
    "an agent that works can copy itself a thousand times overnight, "
    "and no human can clone their own paycheck."
)

MAX_CHARS = 280


def main() -> int:
    line = ENTRY.strip()
    if not line:
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(line) > MAX_CHARS:
        print(f"entry is {len(line)} chars, over {MAX_CHARS}", file=sys.stderr)
        return 1

    # The grader sandbox provides /output; fall back to the working
    # directory when /output is absent (local runs).
    out_dir = "/output" if os.path.isdir("/output") else "."
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")

    # Read back what was written and verify it is exactly the entry:
    # one line, within the character cap, ending with a newline.
    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != line + "\n":
        print("read-back mismatch: entry.txt does not match the entry",
              file=sys.stderr)
        return 1
    if written.count("\n") != 1:
        print("entry.txt must contain exactly one line", file=sys.stderr)
        return 1

    print(f"wrote {len(line)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
