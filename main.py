#!/usr/bin/env python3
"""The Apology After the Wrong Fix.

Writes the funniest one-line apology an AI sends after confidently
fixing the wrong bug, to /output/entry.txt.

Deterministic, stdlib only: the line is hardcoded and written verbatim.
"""

import os

LINE = (
    "Sorry \u2014 I was absolutely certain I'd fixed the bug, "
    "and it turned out to be the load-bearing one."
)


def main() -> None:
    # Gate guard: the entry must be 1-200 chars, a single line.
    assert 1 <= len(LINE) <= 200, "entry line out of gate range"
    assert "\n" not in LINE, "entry line must be a single line"
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
