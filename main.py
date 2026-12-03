#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single funny excuse for being late to work to
/output/entry.txt (1-120 characters, UTF-8).

SPDX-License-Identifier: MIT
"""

import os

# The sealed gate counts the raw characters of /output/entry.txt:
# 1-120 characters, UTF-8, not only white space. Enforce it here so a
# bad line can never reach the gate.
MAX_CHARS = 120

LINE = (
    "I followed my sat-nav's shortcut through a car wash and arrived "
    "clean, late, and smelling of wax."
)


def main() -> None:
    line = LINE.strip()
    assert line, "line must not be only white space"
    assert len(line) <= MAX_CHARS, f"line is {len(line)} chars, max {MAX_CHARS}"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the line with no trailing newline: the sealed scorer counts
    # the raw characters of /output/entry.txt (1-120), so the file holds
    # exactly the line and nothing else.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read it back and verify what the gate will see.
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == line, "entry.txt does not hold exactly the line"
    assert 1 <= len(written) <= MAX_CHARS and written.strip()
    print(f"Wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
