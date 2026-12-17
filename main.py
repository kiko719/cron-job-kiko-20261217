"""Cron Job Confessions: one line, at most 140 characters.

The excuse treats the monthly schedule as a family the bugs left
home from: they grew up out there and came back with dependencies.
That is why the agent now checks in every minute instead.
"""

import os
from pathlib import Path

EXCUSE = (
    "I run every minute because monthly is where bugs grow up, "
    "get married, and come back with dependencies."
)
LIMIT = 140


def check(text):
    # Brief: exactly one line, no padding, within the 140-char cap.
    if not text or text != text.strip():
        raise ValueError("excuse must be non-empty with no padding")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must fit on a single line")
    if len(text) > LIMIT:
        raise ValueError(f"{len(text)} chars exceeds the {LIMIT} cap")
    return len(text)


def main():
    check(EXCUSE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
