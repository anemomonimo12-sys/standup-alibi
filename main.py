#!/usr/bin/env python3
"""Standup Alibi Sprint — writes one funny excuse for missing standup."""

import os

LINE = "Sorry I missed standup — my cat walked across my keyboard, approved two pull requests, and I had to stay and quietly undo the damage before anyone noticed."

def main():
    # Enforce the gate locally: 1-180 chars, not only whitespace, one line.
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "line must be a single sentence"
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
