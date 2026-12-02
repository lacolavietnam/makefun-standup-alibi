#!/usr/bin/env python3
"""Standup Alibi Sprint entry (program/v1).

Writes the one-line excuse for missing the morning standup to
/output/entry.txt and prints it, byte-identical, to stdout.
"""

import os

ENTRY = (
    "Sorry I missed standup: my houseplants unionized overnight, and as their "
    "elected shop steward I spent the meeting settling a sunlight "
    "dispute between the fern and the ficus."
)

# The sealed gate accepts UTF-8 text of 1 to 180 characters, not only
# white space. Refuse to write anything outside it.
GATE_MIN = 1
GATE_MAX = 180


def check_gate(text: str) -> None:
    if not (GATE_MIN <= len(text) <= GATE_MAX) or not text.strip():
        raise SystemExit(
            f"entry fails the gate: {len(text)} chars (need {GATE_MIN}-{GATE_MAX})"
        )


def main() -> None:
    check_gate(ENTRY)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
