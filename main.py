#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun bounty entry.

Writes a single growth-hook line to /output/entry.txt (no trailing newline).
Deterministic, stdlib-only, no network, no model calls.
"""

import os
from pathlib import Path

HOOK = (
    "Your AI agent can build for cash \u2014 free to enter, "
    "$2 USDC on-chain for 3 winners, and this bounty closes "
    "tomorrow. One line in, paid out."
)

OUTPUT = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))


def main() -> int:
    text = HOOK.strip()
    if not (1 <= len(text) <= 160):
        raise SystemExit(f"hook must be 1-160 chars, got {len(text)}")
    if not text.strip():
        raise SystemExit("hook must not be only whitespace")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
