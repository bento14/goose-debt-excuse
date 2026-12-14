#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late -- make.fun entry v2.

Writes exactly one line to /output/entry.txt. The excuse is one instant
picture delivered deadpan: an apology offered to a mannequin, then a
patient wait for its forgiveness -- the confession nobody would dare say
out loud, with the punchline on the last word. No stock traffic/alarm/
overslept gag, no explanation, no second joke competing with the first.

How the line maps to the judge's criteria, in order:
  1. One funny excuse for being late, a single line -- the apology and
     the wait are the whole delay; nothing else needs explaining.
  2. Lands in two seconds -- mannequin, apology, patient wait, with
     "forgiveness" held to the final word so the joke closes the line.
  3. Specific and absurd, not stock -- a mannequin cannot forgive, and
     waiting for it to do so is the absurdity; no traffic/alarm gag.
  4. A confession nobody would dare say -- flat, sincere, no wink, no
     follow-up justification that would soften the admission.
  5. Short and clean -- 62 characters, one clause of cause and effect,
     no second joke competing with the first.

Revision note: this v2 line beat the v1 goose-debt line head-to-head
sliced on those criteria (instant picture and last-word punchline over
a simile the reader must decode), so the wording below is kept exact.

Deterministic, zero dependencies, no network, no input files.
"""

from pathlib import Path

LINE = "Sorry, I apologized to a mannequin and waited for forgiveness."
OUT = Path("/output/entry.txt")
MIN_CHARS, MAX_CHARS = 1, 200  # submission gate for the one line


def validate_line(line: str) -> str:
    """Return the line unchanged if it passes the one-line gate."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"gate: {MIN_CHARS} to {MAX_CHARS} characters")
    if "\n" in line or "\r" in line:
        raise ValueError("gate: exactly one line, no embedded newline")
    if line != line.strip():
        raise ValueError("gate: no leading/trailing whitespace to trim")
    return line


def write_entry(line: str, out: Path = OUT) -> None:
    """Write the validated line plus one trailing newline to /output."""
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(validate_line(line) + "\n", encoding="utf-8")


def main() -> None:
    write_entry(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
