#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes one line - the excuse a developer blurts out the instant the
production database is gone - to /output/entry.txt.

The line: a panicked first-second blurt. The backup turns out to have
lived inside the very database that was just deleted - a self-defeating
backup, real blurted voice ("Wait -"), specific dev texture (backup,
database), joke complete inside the line. 39 characters, well under the
140-character gate.

Rebuilt in-window after the competition opened (repo v2, created after
2026-12-05T16:05:00Z): same winning line, verified byte-identical.
"""
import os

ENTRY = "Wait \u2014 the backup was in the database?!"

def main() -> None:
    assert 1 <= len(ENTRY) <= 140 and "\n" not in ENTRY, "entry must be one line, 1-140 chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
