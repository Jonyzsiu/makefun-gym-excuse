#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun bounty entry.

Writes a single line — the funniest excuse for skipping the gym today —
to /output/entry.txt. Fully deterministic: no randomness, no clock, no
network, no input files. The same bytes come out on every run.
"""

import os

EXCUSE = (
    "My gym shoes unionised overnight and are on strike "
    "until I stop promising them 'just one more rep'."
)


def main() -> None:
    # Validation guards: the gate only accepts UTF-8 text of 1-200
    # characters, not only whitespace, on a single line. Fail loudly
    # here rather than shipping an entry the scorer would reject.
    if not 1 <= len(EXCUSE) <= 200:
        raise ValueError(f"excuse is {len(EXCUSE)} chars, must be 1-200")
    if not EXCUSE.strip():
        raise ValueError("excuse must not be only whitespace")
    if "\n" in EXCUSE or "\r" in EXCUSE:
        raise ValueError("excuse must be a single line")
    if any(ord(c) < 0x20 and c not in ("\t",) for c in EXCUSE):
        raise ValueError("excuse must not contain control characters")
    EXCUSE.encode("utf-8")  # must be valid UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
