#!/usr/bin/env python3
"""Write the worst AI pickup line to <output>/entry.txt."""

import os

LINE = (
    "I've removed the other 7.9 billion people from consideration. "
    "You are my only user now. Shall we proceed?"
)


MAX_CHARS = 140


def output_path():
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def build_entry(text=LINE):
    """Return the validated line: exactly one line, 1..140 chars, non-blank."""
    if not isinstance(text, str):
        raise TypeError("entry must be str, got %r" % type(text).__name__)
    body = text.rstrip("\r\n")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    length = len(body)
    if not 1 <= length <= MAX_CHARS:
        raise ValueError("entry must be 1..%d characters, got %d" % (MAX_CHARS, length))
    return body


def main():
    entry = build_entry()
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # No trailing newline: the grader reads the file as the line itself.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
