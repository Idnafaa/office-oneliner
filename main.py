"""Office one-liner: the quick question that turned into a meeting.

A coworker emails what they call a quick question, and the manager answers
not with words but with a calendar invite, still titled "Quick Question",
for 45 minutes. The laugh sits in the gap between the word "quick" and the
meeting it summons. The program below builds that single line and writes it
to the entry file, the same bytes on every run.
"""

import os
from pathlib import Path

OPENING = "I emailed a quick question and my manager answered with a calendar invite: "
CLOSER = "'Quick Question (45 mins)'."

GATE_MIN, GATE_MAX = 1, 280
DIR_ENV_VARS = ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR")
DEFAULT_DIR = Path("/output")


def output_target() -> Path:
    """Pick the entry file: a harness directory first, else /output.

    The grader runs this from a read-only directory, so the target is never
    relative to the current working directory.
    """
    for var in DIR_ENV_VARS:
        raw = os.environ.get(var, "").strip()
        if raw:
            return Path(raw) / "entry.txt"
    return DEFAULT_DIR / "entry.txt"


def within_gate(text: str) -> bool:
    """True when the line fits the competition's 1..280 character gate."""
    return GATE_MIN <= len(text) <= GATE_MAX and bool(text.strip())


def one_liner() -> str:
    """Assemble the joke and check it against the competition's gate."""
    text = " ".join((OPENING + CLOSER).split())
    if not within_gate(text):
        raise ValueError(f"entry is {len(text)} chars; gate wants {GATE_MIN}..{GATE_MAX}")
    return text


def main() -> None:
    destination = output_target()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(one_liner() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
