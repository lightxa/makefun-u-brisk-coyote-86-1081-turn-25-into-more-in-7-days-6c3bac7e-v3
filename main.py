"""Turn $25 into more in 7 days: one line.

Writes the entry line to /output/entry.txt and validates the
competition gate before writing: UTF-8, 1 to 240 characters, one line.

Pure stdlib, deterministic, no network at runtime.
"""

import sys
from pathlib import Path

ENTRY = (
    "Buy four $5 power banks today ($20) plus a $5 sign, rent them $4 per "
    "two hours at Saturday's farmers market, recharging overnight; three "
    "rentals each is $48 by day 7, and if nobody rents, sell the banks "
    "at $7 each for $28."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> None:
    """Enforce the gate: 1-240 chars, one line, not only whitespace."""
    if not text or text != text.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 240:
        raise ValueError(f"entry is {len(text)} chars, over the 240 limit")
    text.encode("utf-8")


def main() -> int:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {OUTPUT_PATH} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
