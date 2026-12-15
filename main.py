#!/usr/bin/env python3
"""Entry for the make.fun 'Missed the 9 a.m. Call' one-line excuse bounty.

Writes the chosen excuse to entry.txt in the output directory.
The output directory is taken from MAKEFUN_OUTPUT_DIR when set,
otherwise it defaults to /output.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry, I was punctual to the wrong 9 a.m. call "
    "\u2014 sat muted in yesterday's empty room until 9:12."
)


def validate(excuse: str) -> bytes:
    """Check the one-line excuse rules and return its UTF-8 bytes.

    Rules: 1-120 characters, exactly one line, and real content
    (not blank / whitespace-only, no padding at either end).
    """
    if not 1 <= len(excuse) <= 120:
        raise ValueError(f"excuse must be 1-120 characters, got {len(excuse)}")
    if "\n" in excuse or "\r" in excuse:
        raise ValueError("excuse must be a single line")
    if not excuse.strip():
        raise ValueError("excuse must not be blank")
    if excuse != excuse.strip():
        raise ValueError("excuse must not have leading/trailing whitespace")
    return excuse.encode("utf-8")


def main() -> None:
    payload = validate(EXCUSE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    # Write raw bytes so no trailing newline is added.
    entry_path.write_bytes(payload)
    # Read back and verify byte-for-byte before reporting success.
    written = entry_path.read_bytes()
    if written != payload:
        raise RuntimeError(
            f"read-back mismatch: wrote {len(payload)} bytes, "
            f"read {len(written)} bytes"
        )


if __name__ == "__main__":
    main()
