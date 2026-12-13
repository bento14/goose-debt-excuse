#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late -- make.fun entry.

Writes exactly one line to /output/entry.txt. The excuse is a concrete,
absurd scene delivered deadpan: a goose waiting by the car like a debt
collector, and the narrator too cowardly to go outside -- the excuse
nobody would dare say out loud. No stock traffic/alarm/overslept gag,
no explanation, no second joke competing with the first.

Deterministic, zero dependencies, no network, no input files.
"""

from pathlib import Path

LINE = "Sorry, a goose stood by my car like I owed it money, so I stayed inside."
OUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 200, "gate: 1 to 200 characters"
    assert "\n" not in LINE, "gate: one line"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
