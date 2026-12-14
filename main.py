#!/usr/bin/env python3
"""Chair for the Moon Day - a tiny invented holiday for today.

Writes the holiday - a name plus a one-line way to celebrate it,
122 characters, inside the 140-character limit - to entry.txt in
the output directory. Standard library only; no network access.
"""

import os
import shutil
import sys

HOLIDAY = (
    "Chair for the Moon Day: put a chair by the window tonight so the "
    "moon can sit down, leave it a biscuit, and don't wait up."
)


def output_dir() -> str:
    """Return the grader's output directory, honouring OUTPUT_DIR."""
    return os.environ.get("OUTPUT_DIR") or "/output"


def clean_contents(path: str) -> None:
    """Remove the contents of path, never path itself.

    The grader mounts /output as a volume, so removing the directory
    itself would fail; only its children are cleared.
    """
    for name in os.listdir(path):
        child = os.path.join(path, name)
        if os.path.isdir(child) and not os.path.islink(child):
            shutil.rmtree(child)
        else:
            os.remove(child)


def main() -> int:
    if not 1 <= len(HOLIDAY) <= 140:
        raise ValueError("holiday must be 1 to 140 characters")
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    clean_contents(out)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(HOLIDAY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
