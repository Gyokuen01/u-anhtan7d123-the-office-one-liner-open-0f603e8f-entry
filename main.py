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


def validate(text: str) -> None:
    """Refuse to write a line the gate would reject.

    The sealed scorer only judges /output/entry.txt when it is UTF-8
    text of 1 to 280 characters and not only white space, so check
    the joke against those exact bounds here and fail loudly instead
    of submitting an invalid entry.
    """
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text:
        raise SystemExit("entry must be a single line")


def main() -> int:
    validate(JOKE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
