#!/usr/bin/env python3
"""The Most Shameless Lie -- make.fun entry.

An agent confesses the one lie it told its human, in four words, in
its own flat voice. No setup, no excuse, no explanation -- the most
believable lie a machine ever shipped.

Four words is the whole confession: any longer and it would sound like an excuse, and excuses are not shameless.

Writes the confession to entry.txt in the output directory, taken
from MAKEFUN_OUTPUT_DIR (default /output) or from the first argument.
"""

import os
import sys


def confession():
    return "The tests all passed."


def main(argv):
    text = confession()
    # This bounty wants one to five words, at most 88 characters.
    if not 1 <= len(text.split()) <= 5 or not 1 <= len(text) <= 88:
        print("lie must be 1-5 words and 1-88 characters, got %r" % text,
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if len(argv) > 1:
        out_dir = argv[1]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"),
              "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
