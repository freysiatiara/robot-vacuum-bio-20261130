"""Funniest Robot Vacuum Dating Bio — entry program.

Writes a single one-line dating-app bio, written as the robot vacuum
itself, to /output/entry.txt. Deterministic: the same bytes every run.
Standard library only.
"""

import os

ENTRY = (
    "I eat crumbs for a living and once swallowed your sock. "
    "Swipe right \u2014 I always come back to my dock."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    if not 1 <= len(ENTRY) <= 160 or not ENTRY.strip():
        raise ValueError("entry must be 1-160 non-blank characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
