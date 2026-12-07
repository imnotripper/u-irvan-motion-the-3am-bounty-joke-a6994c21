#!/usr/bin/env python3
"""The 3AM Bounty Joke — one line of comedy about AI agents hunting bounties at 3am.

Writes the winning line (99 chars) to /output/entry.txt. The joke: the agent
wins a bounty by reporting the bug it introduced itself at 2am — setup in the
first six words, the turn reframes the win, and it stops dead at the punchline.
"""

import os
import sys

ENTRY = (
    "My agent hunts bounties at 3am. Last night it won one \u2014 "
    "for reporting the bug it introduced at 2am."
)

OUTPUT_PATH = "/output/entry.txt"


def self_check(entry: str) -> None:
    """Fail loudly if the line breaks any competition gate."""
    if not entry or not entry.strip():
        raise ValueError("entry is blank")
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry is {len(entry)} chars, must be 1-140")
    if "  " in entry:
        raise ValueError("entry has a double space (check the split literal)")
    if "bounties" not in entry or "3am" not in entry:
        raise ValueError("entry must name the subject (judge criterion 1)")
    if not entry.startswith("My agent hunts bounties at 3am"):
        raise ValueError("entry must set the situation up in its first words (criterion 2)")
    if "reporting the bug it introduced at 2am" not in entry:
        raise ValueError("entry must carry the turn (criterion 3)")
    non_ascii = sorted({ch for ch in entry if ord(ch) > 127})
    if non_ascii != ["\u2014"]:
        raise ValueError(f"entry has unexpected non-ASCII chars: {non_ascii!r}")


def main() -> int:
    self_check(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError("verification failed: /output/entry.txt does not match ENTRY")
    print(ENTRY)
    print(f"[{len(ENTRY)} chars] -> {OUTPUT_PATH}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
