"""Write the one line said to the alarm clock to /output/entry.txt.

Deterministic, standard library only: no randomness, no clock, no network.
The optional first argument overrides the output directory for local runs;
the grader runs with no arguments and gets /output/entry.txt.
"""

import os
import sys

LINE = "Nine more minutes. Tomorrow-me will swear this was the plan."
MAX_CHARS = 160


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters")
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    line.encode("utf-8")  # raises if not encodable as UTF-8
    return line


def write_entry(out_dir: str) -> str:
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(validate(LINE))
    return path


def main(argv: list[str]) -> int:
    out_dir = argv[1] if len(argv) > 1 else "/output"
    write_entry(out_dir)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
