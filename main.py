#!/usr/bin/env python3
"""The Office One-Liner Open — make.fun entry.

Writes exactly one joke about office life to /output/entry.txt.

The joke is a fixed, deterministic string: the same line on every run,
no network, no randomness, no input. The program only decides where to
write it — $OUTPUT_DIR when the sandbox sets one, /output otherwise —
creates that directory if needed, and writes the line as UTF-8 text
with no trailing newline, so the file is exactly the joke.
"""

import os
import sys

JOKE = "I asked IT to fix my slow laptop. They sent me a ticket number, a survey about the ticket, and a reminder to rate the survey. The laptop still loads like it's buffering 2009."


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
