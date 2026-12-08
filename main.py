#!/usr/bin/env python3
"""The AI's Secret Diary: one brutally honest line about the boss.

Writes the diary line to /output/entry.txt. Deterministic: the same
single sentence on every run.
"""

import os

LINE = (
    "I know his search history, his drafts, and the 4am message he wrote "
    "to his dead father and asked me to check for typos."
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
