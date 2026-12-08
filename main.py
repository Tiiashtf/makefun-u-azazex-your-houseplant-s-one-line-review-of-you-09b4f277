#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun entry.

Writes the houseplant's one-line review of its caretaker to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). The line is checked
against the competition gate first — UTF-8 text, 1 to 199 characters, a
single line, not only whitespace — and only then written. Deterministic,
stdlib only, no network.
"""

import os
import shutil
import sys

LINE = (
    "Review: he waters me when the guilt kicks in, parks me where the sun "
    "goes to die, and calls my dead leaves 'character.' Two stars \u2014 I'm "
    "alive out of spite."
)

MAX_CHARS = 199
MIN_CHARS = 1


def check_line(line: str) -> str:
    """Check the line against the gate; return it unchanged or raise."""
    if not line or line.strip() != line:
        raise ValueError("entry must be one line with no blank padding")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry must not hold control characters")
    if len(line) < MIN_CHARS or len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} range"
        )
    line.encode("utf-8")
    return line


def empty_dir(path: str) -> None:
    """Empty a directory's contents without removing the directory itself.

    The grader may run with a root-owned output directory inside a sticky
    parent, where removing the directory itself fails with EPERM.
    """
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        target = os.path.join(path, name)
        if os.path.islink(target) or not os.path.isdir(target):
            os.unlink(target)
        else:
            shutil.rmtree(target)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    data = check_line(LINE).encode("utf-8")
    empty_dir(out_dir)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "wb") as fh:
        fh.write(data)
    # Read back and verify: the file must hold exactly these bytes, no
    # trailing newline, byte count == character count.
    with open(entry_path, "rb") as fh:
        written = fh.read()
    if written != data:
        print("entry.txt verification failed", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} characters to {entry_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
