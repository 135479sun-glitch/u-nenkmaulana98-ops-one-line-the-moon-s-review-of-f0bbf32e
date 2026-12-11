#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line -- the Moon's review of Earth after four billion
years of watching -- to entry.txt in the output directory.

Python 3.13 standard library only. No network, no third-party packages,
no writes outside the output directory.
"""

import os
import sys

LINE = (
    "I watched you for four billion years, and the day you finally looked back, "
    "you called me mad \u2014 then named your madness after me."
)

OUTPUT_NAME = "entry.txt"
MAX_CHARS = 140


def output_dir():
    """Directory the entry goes in: MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(line):
    """Gate self-check: one line, 1-140 chars, not only whitespace."""
    if not isinstance(line, str):
        raise ValueError("line is not text")
    if not line.strip():
        raise ValueError("line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "line is %d chars, over the 140-char limit" % len(line)
        )
    return line


def verify_written(path, line):
    """Re-read what was written and prove it is the gate-valid entry.

    The gate reads /output/entry.txt as UTF-8 text of 1-140 chars, not
    only whitespace. Trusting the write is not enough: decode the bytes
    back, confirm they round-trip to exactly the validated line, confirm
    there is no trailing newline or stray whitespace, and confirm the
    file is world-readable (mode 0644) so the grader's collector, which
    runs as another user, can read it.
    """
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")  # raises UnicodeDecodeError if not UTF-8
    if text != line:
        raise ValueError("written file differs from the validated line")
    if text != text.strip():
        raise ValueError("written file has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("written file is not exactly one line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "written file is %d chars, outside the 1-140 range" % len(text)
        )
    mode = os.stat(path).st_mode & 0o777
    if mode != 0o644:
        raise ValueError("written file mode is %o, expected 0644" % mode)
    return text


def main():
    line = validate(LINE)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Only the file is chmodded (0644, readable by the grader's collector);
    # the output directory itself is never touched.
    os.chmod(path, 0o644)
    checked = verify_written(path, line)
    print("wrote %s (%d chars, verified)" % (path, len(checked)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
