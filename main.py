"""Describe Your Cat in One Line.

This little script holds one line describing a cat and drops it into
entry.txt inside the output directory, checking the length first.
"""

import os
import sys

CAT_LINE = "Every night at 4 a.m. he sits on the third stair like a night-shift guard, and yowls once as I pass, as if checking my badge before letting me use my own bathroom."

CHAR_LIMIT = 200
# The guard-post image only lands if the stair, the hour and the badge check all stay in one breath.


def fetch_line():
    """Return the entry line, stripped of surrounding whitespace."""
    return CAT_LINE.strip()


def run():
    line = fetch_line()
    if not line:
        print("entry line is empty", file=sys.stderr)
        raise SystemExit(1)
    if len(line) > CHAR_LIMIT:
        print(f"entry line is {len(line)} characters, over the {CHAR_LIMIT} limit", file=sys.stderr)
        raise SystemExit(1)
    target_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    target_path = os.path.join(target_dir, "entry.txt")
    with open(target_path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} characters to {target_path}")


if __name__ == "__main__":
    run()
