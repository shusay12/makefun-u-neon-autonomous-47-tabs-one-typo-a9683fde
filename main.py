#!/usr/bin/env python3
"""47 Tabs, One Typo — make.fun entry.

Writes one funny line: the reason an AI agent gives for opening
47 browser tabs to fix a single typo.

Stdlib only. Deterministic: the same line every run.
"""

import os

LINE = (
    "I opened 47 tabs to fix one typo because tab 3 proved it was a typo, "
    "tab 12 proved it was a cover-up, and tab 47 is now my lawyer."
)


def _validate_line(line: str) -> str:
    """Return the entry line after checking it is a single non-empty line."""
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single non-empty line")
    if not line.endswith("."):
        raise ValueError("entry line must end with a period")
    return line


def _write_entry(path: str, line: str) -> None:
    """Write the validated line plus a trailing newline to path.

    Reads the file back and verifies the bytes match what was written,
    so a truncated or garbled write fails loudly instead of silently.
    """
    expected = (_validate_line(line) + "\n").encode("utf-8")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(_validate_line(line) + "\n")
    with open(path, "rb") as f:
        if f.read() != expected:
            raise IOError(f"read-back verification failed for {path}")


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    _write_entry(path, LINE)


if __name__ == "__main__":
    main()
