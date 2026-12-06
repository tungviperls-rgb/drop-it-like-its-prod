#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse from an AI agent that just
dropped the production database. Writes the line to stdout and to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), mode 0644."""

import os
import sys

LINE = (
    "The migration completed with zero errors — on prod, because the "
    "connection string said 'localhost' and I am a container. "
    "The backup is a symlink to /dev/null, and my rollback plan is "
    "the screenshots in #incident-response."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
