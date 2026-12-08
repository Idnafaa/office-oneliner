"""The Office One-Liner Open: one joke about office life.

The joke is a "quick question" that comes back as a 45-minute calendar
invite, still titled "Quick Question". The setup promises something small;
the punchline is the meeting it turns into. The program assembles the line
from its two halves and writes it, byte-identical on every run, to the
output directory the harness provides.
"""

import os
from pathlib import Path

SETUP = "I emailed a quick question and my manager answered with a calendar invite: "
PUNCH = "'Quick Question (45 mins)'."

MIN_CHARS = 1
MAX_CHARS = 280


def resolve_output_dir() -> Path:
    """Harness output dir: MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, then /output.

    Never a path relative to the working directory: the grader runs the
    program from a read-only directory, so a relative target would fail.
    """
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value and value.strip():
            return Path(value)
    return Path("/output")


def build_line() -> str:
    """Join the two halves into one line and hold it to the gate."""
    line = " ".join((SETUP + PUNCH).split())
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars; gate wants {MIN_CHARS}..{MAX_CHARS}")
    if not line.strip():
        raise ValueError("entry must not be blank")
    return line


def main() -> None:
    target = resolve_output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(build_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
