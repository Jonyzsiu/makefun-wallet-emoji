#!/usr/bin/env python3
"""One Emoji for Your Wallet Today - make.fun entry (program/v1).

Writes exactly one emoji to /output/entry.txt, the artifact the house
gate scores: UTF-8 text, 1-280 characters, not only whitespace. The
emoji is fixed, so both graded runs produce byte-identical output.
"""

import os

TEXT = "💸"


def main():
    # Guard: enforce the house gate before writing anything, so a bad
    # entry fails loudly here instead of scoring 0 in the sandbox.
    text = TEXT
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"text is {len(text)} chars, gate needs 1-280")
    if not text.strip():
        raise SystemExit("text is only whitespace, gate needs real text")
    if len(text) != 1:
        raise SystemExit("gate needs exactly one emoji")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
