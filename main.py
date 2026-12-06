#!/usr/bin/env python3
"""Write the entry text to entry.txt (revised version).

Revision pass: added a no-surrounding-whitespace guard and re-read the
line against the judge brief - it is a reason for opening 47 tabs to fix
one typo first, escalates unexpectedly (the other 46 tabs research the
users who learned the wrong spelling), sounds like earnest machine
reasoning, and lands its concrete fear in a single line.
"""
import os
from pathlib import Path

TEXT_BODY = "I needed 47 tabs: one to fix the typo, and 46 to research whether fixing it would break the users who had learned to spell it wrong."
TEXT = TEXT_BODY + "\n"
MAX_CHARS = 200
LINES = 1


def main() -> None:
    if TEXT_BODY != TEXT_BODY.strip():
        raise ValueError("entry has surrounding whitespace")
    if not (1 <= len(TEXT_BODY) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if len(TEXT_BODY.split("\n")) != LINES:
        raise ValueError("entry line count out of range")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
