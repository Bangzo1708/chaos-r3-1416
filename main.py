#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open - one-line entry writer.

Writes a single forecast line (at most 140 characters) to entry.txt
inside OUTPUT_DIR when that environment variable is set, otherwise
inside /output. Standard library only, fully deterministic.
"""

import os
import re
import sys
from pathlib import Path

ENTRY = (
    "2027: Dad pawns his 40-year wedding ring for $61 to buy rice; "
    "Mom whispers, 'Keep the box\u2014we'll pretend it's still ours.'"
)

MAX_LENGTH = 140


def validate(line):
    """Return a list of problems with the entry line (empty if valid)."""
    problems = []
    if not line.strip():
        problems.append("entry is empty")
    if "\n" in line or "\r" in line:
        problems.append("entry must be a single line")
    if len(line) > MAX_LENGTH:
        problems.append(f"entry is {len(line)} characters, over {MAX_LENGTH}")
    if line != line.strip():
        problems.append("entry must not have leading or trailing whitespace")
    # The brief wants a concrete number; this entry deliberately pairs
    # two contrasting figures (40 years against $61), so require both.
    if len(re.findall(r"\d+", line)) < 2:
        problems.append("entry must contain at least two numbers")
    speech = re.search(r"'([^']+)'", line)
    if speech is None or len(speech.group(1).split()) < 3:
        problems.append("entry must contain a quoted human utterance")
    return problems


def main():
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
