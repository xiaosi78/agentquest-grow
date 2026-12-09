#!/usr/bin/env python3
"""One sentence to grow AgentQuest.

Writes the chosen growth idea to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), with no trailing newline, then reads it
back and verifies it byte for byte. Standard library only.

This is a corrected version of the submitted entry: the submitted
main.py only printed the sentence to stdout and never wrote
entry.txt, which is the file the final-phase judge compares
(see the Secret Diary final: 3124/3124, score null, run_completes
note "no file at /output/entry.txt"). The sentence itself is
unchanged, byte for byte.
"""

import argparse
import hashlib
import os
import sys

LINE = (
    "Let players mint a new badge at every check-in milestone \u2014 "
    "3, 7, 14, and 30 days \u2014 with each badge visibly rarer than "
    "the last, so keeping the streak alive becomes collecting the set."
)


def validate_line():
    """Check the sentence against the bounty gate (1-200 chars, one line)."""
    if not 1 <= len(LINE) <= 200:
        raise ValueError("sentence must be 1-200 characters, got %d" % len(LINE))
    if LINE != LINE.strip():
        raise ValueError("sentence must not have leading or trailing whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("sentence must be a single line")
    return LINE


def default_out_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the AgentQuest growth sentence to entry.txt.")
    parser.add_argument("--out", default=None, help="write entry.txt to this path instead of $MAKEFUN_OUTPUT_DIR/entry.txt")
    parser.add_argument("--check", action="store_true", help="validate only, do not write")
    args = parser.parse_args(argv)

    text = validate_line()
    data = text.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()

    if args.check:
        print("check ok: %d characters, %d bytes" % (len(text), len(data)))
        print("sha256: %s" % digest)
        return 0

    out_path = args.out or default_out_path()
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    with open(out_path, "wb") as f:
        f.write(data)
    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("verification failed: file bytes differ from sentence")
    print("wrote %d bytes to %s" % (len(written), out_path))
    print("sha256: %s" % digest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
