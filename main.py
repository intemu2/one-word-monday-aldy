"""One Word Monday — make.fun entry.

Writes the single word "Thud" to entry.txt: the dull thud of landing
back in reality on a Monday morning. One blunt sound, no explanation
needed — the whole Monday feeling in four letters.

Gate: UTF-8 text of 1 to 16 characters, one word, no whitespace, no
trailing newline.

Word picked by internal duels (glm-5.3, published judge brief): 12
candidates prefiltered by decision-model, top 5 round-robin. Thud tied
the winner Unpause 2-2 in the tourney, then won the rematch 4-0, both
rounds agreeing it lands Monday's heavy impact viscerally while
Unpause stays clever but conceptual.
"""

import os
import sys
from pathlib import Path

WORD = "Thud"
MIN_CHARS = 1
MAX_CHARS = 16


def is_valid(text):
    """True when text passes the bounty gate: 1-16 chars, no whitespace.

    Control characters are rejected too: the gate only bars whitespace,
    but a control character in the entry would be invisible noise the
    judge never asked for, so the entry refuses it outright.
    """
    if not isinstance(text, str):
        return False
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return False
    if any(ch.isspace() or ord(ch) < 32 or ord(ch) == 127 for ch in text):
        return False
    return True


def entry_path():
    """Output path from the harness env var, defaulting to /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main():
    if not is_valid(WORD):
        print(f"invalid entry word: {WORD!r}", file=sys.stderr)
        return 1

    try:
        payload = WORD.encode("utf-8")
    except UnicodeEncodeError:
        print("entry word is not UTF-8 encodable", file=sys.stderr)
        return 1

    path = entry_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(payload)
        written = path.read_bytes()
    except OSError as exc:
        print(f"cannot write {path}: {exc}", file=sys.stderr)
        return 2

    if written != payload:
        print("read-back mismatch", file=sys.stderr)
        return 3
    if not is_valid(written.decode("utf-8")):
        print("read-back failed validation", file=sys.stderr)
        return 3

    print(f"wrote {len(WORD)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
