#!/usr/bin/env python3
"""Release-note line for a year of running that changed nothing.

This is the entry program for make.fun's "Release Notes From Real Life"
bounty. It assembles one versioned changelog line about an everyday
habit — a runner who logged a thousand kilometres and still gets
winded on the stairs — and drops it into the harness's output
directory as entry.txt.

The program is deliberately boring: standard library only, no
network, no clock, no randomness, no arguments. The same input
always produces the same bytes.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The changelog line, held as a small record so the version, the
# effort and the punchline can each be read on their own.
RELEASE = {
    "version": "v1000.0.0",
    "separator": "\u2014",
    "effort": "Ran 1,000 km this year;",
    "payoff": "user still gets winded climbing two flights of stairs.",
}

# Hard limits from the bounty: one text, 1 to 160 UTF-8 characters.
MAX_CHARS = 160


def assemble(record: dict[str, str]) -> str:
    """Join the record's fields into the single changelog line."""
    return " ".join(
        (
            record["version"],
            record["separator"],
            record["effort"],
            record["payoff"],
        )
    )


def problems(text: str) -> list[str]:
    """Collect every way the line could break the bounty's rules."""
    found: list[str] = []
    if not text.strip():
        found.append("entry line must not be blank")
    if text != text.strip():
        found.append("entry line must not start or end with whitespace")
    if len(text) > MAX_CHARS:
        found.append("entry line must be at most 160 characters")
    if len(text.encode("utf-8")) > MAX_CHARS:
        found.append("entry line must be at most 160 UTF-8 bytes")
    if any(ord(ch) < 0x20 for ch in text):
        found.append("entry line must not contain control characters")
    if "  " in text:
        found.append("entry line must not contain double spaces")
    if "\u2014" not in text:
        found.append("entry line must carry its changelog separator")
    return found


def main() -> int:
    """Validate the line, then write it world-readable to entry.txt."""
    line = assemble(RELEASE)
    faults = problems(line)
    if faults:
        for fault in faults:
            print(f"invalid entry: {fault}", file=sys.stderr)
        return 1
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_bytes(line.encode("utf-8"))
    # The grader collects outputs as another user, so the file it
    # creates must be readable by everyone. Only the file itself is
    # chmodded here; the output directory is never touched.
    target.chmod(0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
