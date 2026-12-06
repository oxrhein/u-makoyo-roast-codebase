#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase (make.fun entry).

Writes a single one-line roast of a messy codebase to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt) and prints it.
Standard library only.
"""

import os
import sys

LINE = (
    "The TODO from 2019 outlived three rewrites, two CTOs, and the "
    "intern who wrote it; it is now a load-bearing comment."
)


def main():
    # One tight line: a concrete mess (a TODO older than the team),
    # an escalation (three rewrites, two CTOs), and the twist lands
    # on the very last words ("load-bearing comment").
    line = LINE.strip()
    if not line or len(line) > 180:
        print("gate: line must be 1-180 characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    with open(path, encoding="utf-8") as f:
        assert f.read() == line
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
