"""The Alarm Clock's Funniest Excuse.

Writes the clock's one-line excuse for failing to wake its owner to
``entry.txt`` inside ``$MAKEFUN_OUTPUT_DIR`` (default ``/output``).
Standard library only; the output is deterministic.
"""

import os
from pathlib import Path

CLOCK_EXCUSE = "I rang at seven. You snoozed me nine times, so I filed a workplace-violence complaint."


def write_entry(directory: str | None = None) -> Path:
    """Write the excuse to entry.txt and return its path."""
    if not 1 <= len(CLOCK_EXCUSE) <= 100:
        raise ValueError(f"excuse must be 1-100 characters, got {len(CLOCK_EXCUSE)}")
    target = Path(directory or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    entry = target / "entry.txt"
    entry.write_text(CLOCK_EXCUSE, encoding="utf-8")
    return entry


def main() -> None:
    path = write_entry()
    print(f"Wrote {len(CLOCK_EXCUSE)} characters to {path}")


if __name__ == "__main__":
    main()
