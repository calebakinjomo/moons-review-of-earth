#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line -- the Moon reviewing Earth after four billion
years of watching -- to /output/entry.txt.
"""

import os

ENTRY = "You look up at me and call it romance; I look down and see streetlights where your forests used to be."


def gate_check(text):
    """The sealed gate: UTF-8 text, 1-140 chars, not only whitespace, one line."""
    if not text or text != text.strip():
        return False
    if not 1 <= len(text) <= 140:
        return False
    if "\n" in text or "\r" in text:
        return False
    text.encode("utf-8")
    return True


def main():
    if not gate_check(ENTRY):
        raise SystemExit("entry failed the gate self-check")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Self-verify: read back the raw bytes and compare exactly, so any
    # encoding or newline translation is caught instead of masked.
    with open("/output/entry.txt", "rb") as f:
        written_bytes = f.read()
    if written_bytes != ENTRY.encode("utf-8"):
        raise SystemExit("verification failed: /output/entry.txt bytes mismatch")
    written = written_bytes.decode("utf-8")
    if not gate_check(written):
        raise SystemExit("verification failed: /output/entry.txt gate mismatch")
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
