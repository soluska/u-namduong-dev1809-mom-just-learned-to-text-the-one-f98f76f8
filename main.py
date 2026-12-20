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


def check_entry(entry: str) -> None:
    """Reject anything that would break the one-line entry rules."""
    assert entry, "entry must not be empty"
    assert entry == entry.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert len(entry.splitlines()) == 1, "entry must be exactly one line"
    assert len(entry) <= 120, f"entry is {len(entry)} characters, over the 120 limit"
    lowered = entry.lower()
    for marker in ("http://", "https://", "www.", ".com", ".net", ".org"):
        assert marker not in lowered, f"entry must not contain a link ({marker})"
    assert "@" not in entry, "entry must not contain an @ handle"
    assert "\t" not in entry, "entry must not contain tabs"


def main() -> None:
    check_entry(ENTRY)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")

    # Round-trip check: what landed on disk must be exactly the entry.
    written = target.read_text(encoding="utf-8")
    assert written == ENTRY + "\n", "written file does not round-trip exactly"
    assert written.rstrip("\n") == ENTRY, "written line differs from ENTRY"
    assert len(written.rstrip("\n")) == len(ENTRY) <= 120

    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
