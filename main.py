#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late -- make.fun entry v2.

Writes exactly one line to /output/entry.txt. The excuse is one instant
picture delivered deadpan: an apology offered to a mannequin, then a
patient wait for its forgiveness -- the confession nobody would dare say
out loud, with the punchline on the last word. No stock traffic/alarm/
overslept gag, no explanation, no second joke competing with the first.

Deterministic, zero dependencies, no network, no input files.
"""

from pathlib import Path

LINE = "Sorry, I apologized to a mannequin and waited for forgiveness."
OUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 200, "gate: 1 to 200 characters"
    assert "\n" not in LINE, "gate: one line"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
