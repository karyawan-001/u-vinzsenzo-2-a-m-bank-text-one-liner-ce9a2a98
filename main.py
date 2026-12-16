#!/usr/bin/env python3
"""Write one 2 A.M. text from a bank account to its owner."""

import os
from pathlib import Path


LINE = (
    "bestie. it's me, your checking account. it's 2:07 a.m., you bought "
    "a $189.99 nacho cheese fountain and left me $23.41. "
    "we have never owned chips. not once."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
