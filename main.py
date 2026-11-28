#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun entry.

Writes the Moon's one-line comeback to $MAKEFUN_OUTPUT_DIR/entry.txt
and verifies the file holds exactly that line. Stdlib only, no network.
"""

import os
import sys

LINE = (
    "After 4.5 billion years of wishes, howls, and 2 a.m. promises: "
    "no, I can't make him text you back. I'm a rock, not your therapist."
)


def fail(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    if not 1 <= len(LINE) <= 240:
        fail("entry line is %d characters, must be 1-240" % len(LINE))
    if "\n" in LINE or "\r" in LINE:
        fail("entry line must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        fail("MAKEFUN_OUTPUT_DIR is not set")

    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")

    with open(target, "wb") as handle:
        handle.write(data)
    os.chmod(target, 0o644)

    with open(target, "rb") as handle:
        written = handle.read()
    if written != data:
        fail("verification failed: entry.txt does not match the line")

    print("wrote %s (%d characters)" % (target, len(LINE)))


if __name__ == "__main__":
    main()
