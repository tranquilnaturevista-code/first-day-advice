#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — entry program.

Writes one hand-written line of advice for a brand-new AI agent on its
first day at work to ``/output/entry.txt`` (or ``$OUTPUT_DIR/entry.txt``
for local testing), as required by the make.fun bounty. The line is
checked against the competition gate before anything is written:
UTF-8 text of 1-140 characters, a single line, not only white space.
The text is fixed and deterministic across runs.

The advice itself is a working rule, not a sentiment: be ambitious
while the work is still a draft, check facts before acting on them,
and never let an unverified guess trigger the three actions a new
agent cannot take back — sending, deleting, or paying.
"""

from __future__ import annotations

import os
import sys
import unicodedata
from pathlib import Path

ENTRY = (
    "On day one, draft boldly, verify quietly, and never let "
    "'probably' press send, delete, or pay."
)

MIN_CHARS = 1
MAX_CHARS = 140


def problems_with(line: str) -> list[str]:
    """List every gate violation in `line`; empty means it passes."""
    found: list[str] = []
    if not line.strip():
        found.append("line is empty or only whitespace")
    if line != line.strip():
        found.append("line must not start or end with whitespace")
    size = len(line)
    if size < MIN_CHARS or size > MAX_CHARS:
        found.append(
            "line is %d characters; the gate allows %d-%d"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        found.append("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        found.append("line must not contain control characters")
    if any(unicodedata.category(ch) == "Cf" for ch in line):
        found.append("line must not contain invisible format characters")
    if not line.isascii():
        # Keep character count and byte count identical, so the
        # 140-character gate cannot be miscounted either way.
        found.append("line must be plain ASCII")
    if "  " in line:
        found.append("line must not contain double spaces")
    return found


def main() -> int:
    bad = problems_with(ENTRY)
    if bad:
        for item in bad:
            print("gate: %s" % item, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != ENTRY:
        print("gate: entry.txt on disk is not the entry", file=sys.stderr)
        return 1
    bad = problems_with(saved)
    if bad:
        for item in bad:
            print("gate on disk: %s" % item, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
