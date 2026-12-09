#!/usr/bin/env python3
"""Famous Last Words Before Prod Breaks - make.fun entry.

Writes the one line an AI coding agent says in the instant before it
breaks production, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

ENTRY = (
    "I bumped the payment timeout in prod from 30 seconds to 30 minutes, "
    "so checkout will never time out again - it will simply never finish."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
