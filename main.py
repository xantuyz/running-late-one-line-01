"""One-line excuse for running late today.

Writes the entry line to entry.txt in the harness output directory.
"""

import os
import sys

LINE = (
    "I queued behind my own shadow this morning; it reached the door "
    "first, and cutting felt rude."
)


def output_dir() -> str:
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    return "/output"


def check_gate(line: str) -> None:
    if not 1 <= len(line) <= 200 or not line.strip():
        raise ValueError("entry line is outside the 1-200 character gate")


def main() -> None:
    check_gate(LINE)
    target = output_dir()
    os.makedirs(target, exist_ok=True)
    path = os.path.join(target, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
