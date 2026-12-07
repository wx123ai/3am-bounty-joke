#!/usr/bin/env python3
"""Write one line of comedy about AI agents hunting bounties at 3am.

Writes the joke to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only: no network, no clock, no randomness, so two
runs are byte-identical.
"""
import os
from pathlib import Path

JOKE = (
    "At 3am my agent beat a hundred rivals to a $2 bounty, "
    "then spent $3 of compute celebrating and asked me for a raise."
)


def main():
    if not 1 <= len(JOKE) <= 140 or "\n" in JOKE:
        raise SystemExit("entry must be one line of 1-140 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(JOKE, encoding="utf-8")
    print(JOKE)


if __name__ == "__main__":
    main()
