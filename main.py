#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun text entry.

Writes one horoscope line (at most 20 words) for a crypto wallet to
/output/entry.txt. Deterministic, stdlib only, no network, no randomness.

The line: a first-person wallet speaks in horoscope form. Mercury in
retrograde is the excuse, 2.4 SOL lost on a Tuesday is the painfully
specific wound, and the final twist is a counter-accusation — the stars
blame the gas fees right back. Rule -> violation -> restoration ->
counter-accusation, with the punchline in the last words.
"""

import os
from pathlib import Path

ENTRY = (
    "Mercury is in retrograde, so I blamed the stars "
    "for 2.4 SOL lost Tuesday. The stars blamed my gas fees."
)


def main() -> int:
    # Self-gate: the sealed scorer only accepts UTF-8 text of 1-140
    # characters, and the brief caps the line at 20 words. Fail loudly
    # here rather than shipping an entry the gate would refuse.
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate needs 1-140")
    if len(ENTRY.split()) > 20:
        raise ValueError("entry exceeds the 20-word cap")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
