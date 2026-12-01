"""Write the fixed game pitch as UTF-8 bytes without a trailing newline."""

import os
from pathlib import Path


ENTRY = "Hairline: Deliver sugar by train through cracks in a teacup; chip shortcuts, then seal the tracks before the tea is poured."


def validate_entry(entry: str) -> None:
    """Reject invalid length, blank pitches, and ASCII/Unicode line breaks."""
    if not 1 <= len(entry) <= 140:
        raise ValueError("Entry must contain 1–140 characters.")
    if not entry.strip():
        raise ValueError("Entry must not be only whitespace.")
    if any(separator in entry for separator in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"):
        raise ValueError("Entry must not contain a newline or line separator.")


def main() -> None:
    validate_entry(ENTRY)
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
