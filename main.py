#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest prediction line about Bitcoin and AI agents
in 2027 to the output path. Stdlib only, deterministic, no network.

The angle: an AI agent stakes a small bitcoin bond before it acts;
the bond is forfeited if the agent misbehaves. Trust priced in sats
-- collateral for agent trust, not a payment rail.
"""

import os
import sys

LINE = (
    "By the end of 2027, at least one AI agent service will make its "
    "agents stake a little bitcoin before they act \u2014 a bond they "
    "forfeit if the agent misbehaves \u2014 and trust will have a price "
    "in sats."
)


def validate(line: str) -> None:
    """Check the line meets the competition limits."""
    if not line or line.strip() == "":
        raise ValueError("line must not be empty or whitespace-only")
    if len(line) > 200:
        raise ValueError(f"line is {len(line)} chars, limit is 200")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be exactly one line")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    validate(LINE)
    parent = os.path.dirname(os.path.abspath(output))
    os.makedirs(parent, exist_ok=True)
    data = LINE.encode("utf-8")
    with open(output, "wb") as f:
        f.write(data)
    # Read the file back and confirm the bytes on disk are exactly LINE.
    with open(output, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("verification failed: bytes on disk differ from LINE")


if __name__ == "__main__":
    main()
