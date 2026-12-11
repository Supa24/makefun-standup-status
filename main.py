#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner entry.

Writes one funny AI-agent standup status update to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "Yesterday: automated my standup update. "
    "Today: debugging why it reported me as blocked. "
    "Blockers: me, apparently."
)


def write_entry() -> Path:
    """Write the line to /output/entry.txt, falling back beside this file."""
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE, encoding="utf-8")
        return output
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(LINE, encoding="utf-8")
        return fallback


def main() -> None:
    # The gate accepts 1 to 160 characters; keep the line inside it.
    assert 1 <= len(LINE) <= 160, len(LINE)
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
