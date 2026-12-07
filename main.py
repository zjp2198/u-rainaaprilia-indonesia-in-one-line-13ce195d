#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

One fixed line promotes Indonesia to the world: a single concrete
scene a reader can see, taste, and stand in, ending on a volcano
sunrise that costs nothing. Running this script checks the line
against the bounty gate (one line, 1-280 characters, no surrounding
whitespace) and writes it to ``entry.txt`` in the output directory,
taken from ``MAKEFUN_OUTPUT_DIR`` or defaulting to ``/output``.

Fixed input, no clock, no network, no randomness, standard library
only — every run writes exactly the same bytes.
"""

import os
import sys

INDONESIA_LINE = (
    "In Indonesia the best meal of your life costs two dollars, "
    "arrives on a plastic stool beside a scooter-choked street, and "
    "comes with a cook who insists you eat more \u2014 and the volcano "
    "sunrise the next morning costs nothing at all."
)

MAX_LENGTH = 280
ENTRY_FILENAME = "entry.txt"


def gate_ok(line: str) -> str | None:
    """Return an error message when the line breaks the gate, else None."""
    if line == "" or line.strip() != line:
        return "line must not be empty or padded with whitespace"
    if "\n" in line:
        return "line must be a single line"
    if len(line) > MAX_LENGTH:
        return f"line is {len(line)} chars, over the {MAX_LENGTH} limit"
    if not line.endswith("."):
        return "line must be one complete sentence"
    return None


def save_line(line: str) -> None:
    """Write the line to entry.txt, then read it back to prove it stuck."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    with open(path, encoding="utf-8") as handle:
        if handle.read() != line:
            raise OSError(f"entry.txt on disk differs from the line: {path}")


def main() -> int:
    """Check the gate, save the line, and exit 0 only on success."""
    problem = gate_ok(INDONESIA_LINE)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    try:
        save_line(INDONESIA_LINE)
    except OSError as exc:
        print(f"error: cannot write entry: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
