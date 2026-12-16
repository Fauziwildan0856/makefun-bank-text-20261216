#!/usr/bin/env python3
"""Entry program for the make.fun bounty "2 A.M. Bank Text: One Liner".

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
and verifies it against the gate: UTF-8, 1-179 characters, a single line,
no trailing newline.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "02:03 ALERT: $89.99 to CrystalsForVibes. Balance: $4.12. "
    "Your January memo says 'never again' — I've now read it back to you 14 times."
)

MIN_CHARS = 1
MAX_CHARS = 179


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"

    encoded = ENTRY.encode("utf-8")
    entry_path.write_bytes(encoded)

    # Read back and verify against the gate.
    raw = entry_path.read_bytes()
    assert raw == encoded, "entry.txt bytes do not match the intended UTF-8 encoding"

    text = raw.decode("utf-8")
    assert text == ENTRY, "entry.txt content does not match ENTRY exactly"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS} characters"
    )
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert not text.endswith("\n"), "entry must not end with a newline"
    assert text.endswith("14 times."), "entry must close on its punchline ending"

    print(f"wrote {entry_path} ({len(text)} chars, {len(raw)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
