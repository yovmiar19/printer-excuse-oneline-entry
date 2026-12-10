#!/usr/bin/env python3
"""The Printer Excuse Open — entry program.

Writes one excuse line for a printer that dies at the worst
possible moment, to /output/entry.txt (no trailing newline).
Python standard library only.
"""

import os

ENTRY = "It wants to install a firmware update, right now, at 11:58 PM, two minutes before my deadline."


def main() -> None:
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
