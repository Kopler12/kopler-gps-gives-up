"""Where the GPS Finally Gives Up.

Writes the one line a navigation device says out loud at the moment it
finally gives up on you, to /output/entry.txt (or $OUTPUT_DIR/entry.txt
when OUTPUT_DIR is set, so the entry can be tested locally).

Self-contained: no network, no files outside the repository, deterministic.
"""

import os
import sys
from pathlib import Path

ENTRY = "Fine. You ignored my last nine turns. From here on, I'm just watching you get lost."

MAX_CHARS = 200


def validate_entry(entry: str) -> None:
    """Fail loudly instead of ever writing an invalid gate result."""
    if not entry or not entry.strip():
        sys.exit("error: ENTRY is empty or whitespace-only; refusing to write entry.txt")
    if "\n" in entry or "\r" in entry:
        sys.exit("error: ENTRY must be a single line; refusing to write entry.txt")
    if len(entry) > MAX_CHARS:
        sys.exit(
            f"error: ENTRY is {len(entry)} characters, over the {MAX_CHARS}-character "
            "limit; refusing to write entry.txt"
        )


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
