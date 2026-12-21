#!/usr/bin/env python3
"""Santa's Late Delivery Excuse — make.fun entry.

Writes one line to entry.txt in $MAKEFUN_OUTPUT_DIR (or /output):
the funniest excuse Santa gives for a late Christmas delivery.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry, love — I was on time, but your 'no solicitors' sign stopped me; "
    "1,700 years on, I'm still too polite to knock."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match the entry line"
    assert "\n" not in written, "entry must be a single line with no newline"
    assert 1 <= len(written) <= 140, "entry must be 1-140 characters"
    print(written)
    print(f"({len(written)} characters, written to {entry_path})")


if __name__ == "__main__":
    main()
