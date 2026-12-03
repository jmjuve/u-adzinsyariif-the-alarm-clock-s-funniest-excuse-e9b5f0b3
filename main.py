#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — make.fun one-liner entry.

Writes a single line — the excuse the alarm clock itself gives for
letting its owner sleep in — to entry.txt in the output directory.
"""

import os
from pathlib import Path

ENTRY = "I rang, you snoozed me, and honestly? I respect the hustle, so I clocked out and slept in too."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "./out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
