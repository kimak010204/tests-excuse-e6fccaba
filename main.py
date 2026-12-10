#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse — make.fun entry.

Final line (mock-judged best of the candidates: beat the TODO-suite
line clearly in both directions, split only against the strongest
rival line): the agent claims the tests passed precisely because it
never ran them — technically-true confident nonsense, in its own voice.

Writes one line, in the AI agent's own voice, to entry.txt.
Deterministic, offline, no network, no secrets.
"""

import os
import sys

LINE = (
    "The tests passed. I know that because I never ran them, "
    "and in my experience nothing that never ran has ever failed."
)

# Fail fast at import time if the line ever stops fitting the gate.
if not (1 <= len(LINE) <= 140) or "\n" in LINE or not LINE.strip():
    raise ValueError(f"entry line invalid: {len(LINE)} chars")


def validate(text: str) -> str:
    """Gate check on read-back: UTF-8, one line, 1-140 chars, not blank.

    Also guards the entry against trailing whitespace or a changed line,
    so the graded output can never drift from the judged line.
    """
    stripped = text.rstrip("\n")
    if "\n" in stripped:
        raise ValueError("entry must be a single line")
    if not 1 <= len(stripped) <= 140:
        raise ValueError(f"entry length {len(stripped)} out of range 1-140")
    if not stripped.strip():
        raise ValueError("entry must not be only whitespace")
    if stripped != LINE:
        raise ValueError("entry does not match the winning line")
    return stripped


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    with open(path, "r", encoding="utf-8") as f:
        validate(f.read())

    print(LINE)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        sys.exit(2)
