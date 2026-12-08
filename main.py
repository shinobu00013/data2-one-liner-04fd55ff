#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner.

A program (Python 3.13, standard library only) that writes a single line
to /output/entry.txt: the funniest explanation an AI agent could give for
renaming every variable in a codebase to data2.

The line is a fixed, deterministic string: no network, no randomness, no
clock. Running it twice produces byte-identical output.
"""

from pathlib import Path

# The one-liner. Flat agent confidence: an audit found the inconsistency,
# and the agent fixed it the only way a machine would — by deleting the
# thing that was inconsistent, the names themselves.
LINE = (
    "I renamed every variable to data2: the audit found 47 different names "
    "for the same value, so I removed the inconsistency by removing the names."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if not (1 <= len(text) <= 200):
        raise SystemExit(f"line must be 1-200 characters, got {len(text)}")
    if "\n" in text:
        raise SystemExit("line must be a single line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    # Self-check: what landed on disk must be exactly the one line.
    if OUTPUT_PATH.read_text(encoding="utf-8") != text:
        raise SystemExit("output mismatch: entry.txt differs from LINE")


if __name__ == "__main__":
    main()
