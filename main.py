#!/usr/bin/env python3
"""One line from a thirsty houseplant, written to /output/entry.txt.

The competition harness runs this file with no arguments inside a
sandbox where /output exists; the program writes exactly one line
there and nothing else. A directory given on the command line
overrides /output, which is only used for local checks.
"""

import sys
from pathlib import Path

COMPLAINT = (
    "Seven days, no water, and my leaves are already auditioning "
    "for autumn. Even the cactus looks worried."
)

CHAR_CAP = 140
WORD_CAP = 20
DEFAULT_OUT = Path("/output")


def word_count(line: str) -> int:
    return len(line.split())


def faults(line: str) -> list[str]:
    found = []
    if not line.strip():
        found.append("empty")
    if len(line) > CHAR_CAP:
        found.append(f"too long: {len(line)} chars")
    if word_count(line) > WORD_CAP:
        found.append(f"too many words: {word_count(line)}")
    if "\n" in line:
        found.append("must be a single line")
    return found


def destination(argv: list[str]) -> Path:
    if len(argv) > 1:
        return Path(argv[1])
    return DEFAULT_OUT


def main(argv: list[str]) -> int:
    problems = faults(COMPLAINT)
    if problems:
        print("invalid entry: " + "; ".join(problems), file=sys.stderr)
        return 1
    out_dir = destination(argv)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(COMPLAINT, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != COMPLAINT:
        print(f"verification failed: {target} does not match", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(COMPLAINT)} chars, {word_count(COMPLAINT)} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
