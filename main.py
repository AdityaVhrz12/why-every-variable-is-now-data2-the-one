#!/usr/bin/env python3
"""Entry for 'Why Every Variable Is Now data2: The One-Liner'."""

from __future__ import annotations

import os
import sys
from pathlib import Path

DEFAULT_OUTPUT_PATH = Path("/output/entry.txt")

# Final one-liner: UTF-8, single line, 1..200 chars, non-whitespace.
ONE_LINER = (
    "I renamed every variable to data2 to achieve 100% naming consistency, "
    "since data already had a naming collision."
)


def resolve_output_path(argv: list[str]) -> Path:
    """Return the target output path, defaulting to /output/entry.txt."""
    if len(argv) == 3 and argv[1] == "--output":
        return Path(argv[2])
    if len(argv) == 1:
        return DEFAULT_OUTPUT_PATH
    raise SystemExit("Usage: python3 main.py [--output <path>]")


def validate_entry(text: str) -> str:
    """Ensure the one-liner satisfies the competition gate before writing."""
    if not text or not text.strip():
        raise ValueError("Entry text must not be empty or whitespace-only.")
    if len(text) > 200:
        raise ValueError(f"Entry text exceeds 200 characters (got {len(text)}).")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    return text


def write_entry(output_path: Path, text: str) -> None:
    """Write UTF-8 text with world-readable permissions (0644)."""
    os.umask(0o022)
    if not output_path.parent.exists():
        output_path.parent.mkdir(parents=True, exist_ok=True)
    payload = validate_entry(text).encode("utf-8")
    output_path.write_bytes(payload)
    os.chmod(output_path, 0o644)


def main(argv: list[str] | None = None) -> int:
    target = resolve_output_path(sys.argv if argv is None else argv)
    write_entry(target, ONE_LINER)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
