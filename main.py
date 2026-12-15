#!/usr/bin/env python3
"""The Fridge Texts at 3AM entry.

Dry, slightly needy, and keeping score of every midnight visit;
the last line asks to be closed gently.
"""

import os

ENTRY = (
    "3 a.m. again. You've checked four times; the leftovers are "
    "unchanged, and frankly, so are you. Close me gently."
)

# The sealed gate accepts at most 160 characters on one line.
LIMIT = 160


def main() -> None:
    entry = ENTRY.strip()
    assert 1 <= len(entry) <= LIMIT, f"entry length {len(entry)} outside 1..{LIMIT}"
    assert "\n" not in entry, "the text must stay on one line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(f"entry.txt written: {len(entry)} characters")


if __name__ == "__main__":
    main()
