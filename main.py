#!/usr/bin/env python3
"""Funniest one-line excuse for being late.

Grader contract: the program is run with no arguments as
``python3 -P -s /bot/main.py`` from cwd ``/`` with a read-only ``/bot``,
an empty writable ``/output`` and ``MAKEFUN_OUTPUT_DIR=/output``.
It writes exactly one line (the excuse, 1-160 characters) plus a single
trailing newline to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` and prints the
same line to stdout.

Deterministic: no time, no randomness, no network, no arguments.
Stdlib only.
"""

import os
import stat

EXCUSE = (
    "Sorry I'm late \u2014 I was abducted by aliens, but they dropped me off "
    "at the wrong building because even they couldn't find parking."
)

MAX_LENGTH = 160


def validate(line):
    """Enforce the entry rules: exactly one line, 1-160 characters.

    The line must have no newline or carriage return, no leading or
    trailing whitespace (the file holds exactly the line plus one
    trailing newline), and at most MAX_LENGTH characters.
    """
    if not line:
        raise ValueError("excuse must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if line != line.strip():
        raise ValueError("excuse must not have leading or trailing whitespace")
    if len(line) > MAX_LENGTH:
        raise ValueError("excuse is %d characters, over the %d limit" % (len(line), MAX_LENGTH))
    return line


def main():
    excuse = validate(EXCUSE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(excuse + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(excuse)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
