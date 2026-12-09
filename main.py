#!/usr/bin/env python3
"""Best Excuse Wins — make.fun bounty entry.

Prints a single line: the funniest excuse for missing a deadline, and
also writes the exact same line to ``<output_dir>/entry.txt``. The
output directory is taken from the ``MAKEFUN_OUTPUT_DIR`` environment
variable and defaults to ``/output``.

The program is fully deterministic: it always prints and writes the
exact same bytes, so two runs produce byte-identical output. It uses
only the Python standard library and never touches the network.
"""

import os
import sys

# The entry line: one excuse for missing a deadline, in a single
# sentence (86 characters, well inside the 1-140 gate). The worker
# blames a personified future self — the deadline was delegated, and
# the delegate has now filed a formal complaint. Written for this
# bounty by galih90.
ENTRY = (
    "I outsourced the deadline to my future self, and he just filed "
    "a complaint against me."
)


def main() -> int:
    # Self-check against the gate: a single line, 1-140 characters,
    # not only whitespace. Fail loudly instead of printing an invalid
    # entry.
    if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip() or "\n" in ENTRY:
        raise SystemExit("entry line fails the one-line gate")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
