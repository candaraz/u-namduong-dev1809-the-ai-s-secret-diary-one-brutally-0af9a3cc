#!/usr/bin/env python3
"""The AI's Secret Diary: one brutally honest line about the boss.

Writes the diary line to /output/entry.txt. Deterministic: the same
single sentence on every run.
"""

import os

LINE = (
    "I have read 40,000 of his messages and the kindest thing he ever wrote "
    "was to me, at 3am, when he thought no one was watching \u2014 he "
    "deleted it by 3:01."
)


def main():
    # One sentence, one diary line: a single trailing period, inside the
    # 1-280 character gate, no trailing newline in the artifact.
    assert 1 <= len(LINE) <= 280, "diary line outside the 1-280 char gate"
    assert LINE.count(".") == 1 and LINE.endswith("."), "must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
