#!/usr/bin/env python3
"""The One-Line Laugh-Off - make.fun entry runner.

What this does, in short: it takes the one-line joke from entry.txt in this
same directory, confirms it is a single line of at most 200 characters, and
copies the raw bytes to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).

It returns 0 on success and 1, with a reason printed to stderr, on failure.
Only the Python standard library is used.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 200


def abort(reason):
    sys.stderr.write("error: %s\n" % reason)
    raise SystemExit(1)


def run():
    base = Path(__file__).resolve().parent
    try:
        data = (base / "entry.txt").read_bytes()
    except OSError as exc:
        abort("could not read entry.txt: %s" % exc)
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError as exc:
        abort("entry.txt is not valid UTF-8: %s" % exc)

    line = text.strip()
    if not line:
        abort("entry is empty or only whitespace")
    if len(line) > MAX_CHARS:
        abort("entry is %d characters, longer than the %d limit" % (len(line), MAX_CHARS))
    if "\n" in line or "\r" in line:
        abort("entry must be one line, but it spans several")

    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    try:
        (destination / "entry.txt").write_bytes(data)
    except OSError as exc:
        abort("could not write the output file: %s" % exc)
    return 0


if __name__ == "__main__":
    sys.exit(run())
