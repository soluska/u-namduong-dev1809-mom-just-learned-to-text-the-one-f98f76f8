#!/usr/bin/env python3
"""Write the funniest first text from a mom who just learned to text.

The entry is a single line of at most 120 characters, written to
``entry.txt`` inside ``MAKEFUN_OUTPUT_DIR`` (default ``/output``).
"""

import os
from pathlib import Path

ENTRY = (
    "HI SWEETIE IT'S MOM, WHY AREN'T YOU ANSWERING, I CAN SEE THE BLUE TICKS. "
    "ALSO HOW DO I TURN OFF THE BIG LETTERS"
)


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 120, f"entry is {len(ENTRY)} characters, over the 120 limit"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
