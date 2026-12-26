"""Typing Dots, Then Nothing: The One-Liner Contest entry.

Writes the single entry line to entry.txt inside the output directory
named by MAKEFUN_OUTPUT_DIR, falling back to /output.
"""

import os
from pathlib import Path

ENTRY = (
    "The dots vanished and I realized I'd been practicing my casual "
    '"no worries!" out loud to the empty kitchen for ten minutes.'
)


def output_path() -> Path:
    """Return the entry file path inside the configured output directory."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(output_dir) / "entry.txt"


def check_entry(line: str) -> str:
    """Refuse to write anything but one non-empty line within the cap."""
    if not line.strip() or "\n" in line or len(line) > 140:
        raise ValueError("entry must be one line of 1 to 140 characters")
    return line


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(check_entry(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
