#!/usr/bin/env python3
"""Write the funniest one-line commit message for a 'small refactor'.

The joke is the gap between the understatement and the scale: an AI
agent renames a single thing and the change quietly cascades across
214 files. "One thing" against "in 214 files" is the whole gag, told
in the voice of a real commit subject line.
"""

import os

MESSAGE = "refactor: renamed one thing (in 214 files)"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # No trailing newline on purpose: the gate counts characters 1-140
    # and the tie-break favours the smaller text, so not a byte is wasted.
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(MESSAGE)


if __name__ == "__main__":
    main()
