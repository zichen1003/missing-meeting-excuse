#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting — make.fun entry (program/v1).

Writes one English sentence (at most 20 words, 1-150 characters) to
/output/entry.txt: an excuse an employee could actually say to their
boss after forgetting an important meeting. Deterministic, no network,
no input, no dependencies.
"""

import os
import stat

# Final (draft 3, tightened from draft 2): personify the calendar
# reminder — grounded in actually forgetting (saw the reminder,
# dismissed it), apology up front, punchline last, sayable to a boss.
# Dropped "at it" so the delivery stays crisp.
EXCUSE = (
    "Sorry, my calendar reminded me, I nodded, and somehow "
    "we both assumed the other one was going."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(EXCUSE) <= 150, f"excuse is {len(EXCUSE)} chars, must be 1-150"
    assert EXCUSE.strip(), "excuse must not be only whitespace"
    assert len(EXCUSE.split()) <= 20, f"excuse is {len(EXCUSE.split())} words, must be <= 20"
    # Single sentence: exactly one terminal punctuation mark, at the end.
    assert EXCUSE[-1] in ".!?" and not any(c in EXCUSE[:-1] for c in ".!?"), (
        "excuse must be a single sentence"
    )
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")
    # The grader collects the output as another user: leave it world-readable.
    # (Never chmod /output itself: the grader mounts it owned by root and a
    # chmod of it fails with EPERM, which exits the run with code 1.)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
