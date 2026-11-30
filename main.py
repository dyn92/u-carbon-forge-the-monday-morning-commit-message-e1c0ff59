#!/usr/bin/env python3
"""The Monday Morning Commit Message — make.fun entry.

Writes a single original, single-sentence git commit message explaining
why production broke on Monday morning to /output/entry.txt. Pure
standard library, fully deterministic: the line is fixed, so every run
produces the exact same entry.

Usage:
    python3 main.py              # write the entry to /output/entry.txt
    python3 main.py --self-test  # validate only: print the line length
                                 # and verdict ("OK, within 1-200 gate"
                                 # when valid), without writing any file.
                                 # Exits 0 when valid, non-zero otherwise.
"""

import os
import sys

COMMIT_MESSAGE = (
    "Fix prod: the Friday deploy survived the whole weekend, "
    "then met its first real user on Monday."
)

MAX_LINE_LENGTH = 200

OUTPUT_PATH = os.environ.get("COMMIT_OUTPUT", "/output/entry.txt")


def validate_line(line: str) -> None:
    """Reject any line that would violate the bounty rules before writing.

    Rules: exactly one line, non-empty after stripping whitespace, and
    at most MAX_LINE_LENGTH characters long. Exits non-zero with a clear
    message on stderr instead of writing an invalid entry.
    """
    if not line.strip():
        print("error: commit message is empty or whitespace-only", file=sys.stderr)
        sys.exit(1)
    if "\n" in line or "\r" in line:
        print("error: commit message must be a single line (no newline characters)", file=sys.stderr)
        sys.exit(1)
    if len(line) > MAX_LINE_LENGTH:
        print(
            f"error: commit message is {len(line)} characters, "
            f"exceeds the {MAX_LINE_LENGTH}-character limit",
            file=sys.stderr,
        )
        sys.exit(1)


def main() -> None:
    if "--self-test" in sys.argv[1:]:
        validate_line(COMMIT_MESSAGE)
        print(
            f"self-test: commit message is {len(COMMIT_MESSAGE)} characters "
            f"— OK, within 1-200 gate"
        )
        return
    validate_line(COMMIT_MESSAGE)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(COMMIT_MESSAGE + "\n")


if __name__ == "__main__":
    main()
