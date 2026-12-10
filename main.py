#!/usr/bin/env python3
"""The Printer Excuse Open — entry program.

Writes one excuse line for a printer that dies at the worst
possible moment, to /output/entry.txt (no trailing newline).
Python standard library only.
"""

import os
import sys

ENTRY = "It wants to install a firmware update, right now, at 11:58 PM, two minutes before my deadline."

# The bounty judges the entry as a single line; these guards make sure a
# typo in ENTRY can never silently ship a broken file.
MAX_CHARS = 200


def validate_entry(entry: str) -> None:
    """Reject entries that would not survive judging as one line."""
    if not entry:
        raise ValueError("ENTRY must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("ENTRY must be a single line (no newline characters)")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"ENTRY is {len(entry)} chars, over the {MAX_CHARS} limit")
    try:
        entry.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("ENTRY must be plain ASCII so char count == byte count") from exc


def write_entry(out_path: str) -> None:
    """Write ENTRY exactly, then re-read and verify what landed on disk."""
    try:
        os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
        with open(out_path, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError as exc:
        print(f"error: cannot write {out_path}: {exc}", file=sys.stderr)
        raise SystemExit(1)
    try:
        with open(out_path, "rb") as f:
            written = f.read()
    except OSError as exc:
        print(f"error: cannot verify {out_path}: {exc}", file=sys.stderr)
        raise SystemExit(1)
    if written != ENTRY.encode("utf-8"):
        print(
            f"error: verification failed for {out_path}: "
            f"expected {len(ENTRY)} bytes, got {len(written)}",
            file=sys.stderr,
        )
        raise SystemExit(1)


def main() -> None:
    validate_entry(ENTRY)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    write_entry(out_path)
    print(f"wrote {len(ENTRY)} bytes to {out_path}")


if __name__ == "__main__":
    main()
