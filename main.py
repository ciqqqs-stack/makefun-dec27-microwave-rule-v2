#!/usr/bin/env python3
"""One Polite Rule for the Office Microwave — make.fun entry.

Writes a single ultra-polite, sign-ready rule (<=160 characters) to
/output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt when set.
"""
import os
from pathlib import Path

ENTRY = (
    "Dearest colleagues, please: no fish perfume, no splatter art, "
    "no forgotten mugs, and no beeping solos—this microwave is for "
    "lunch, not folklore."
)


def validate(text: str) -> str:
    """Return text if it is a valid entry, else raise ValueError."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    return text


def output_path() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(override) if override else Path("/output")
    return base / "entry.txt"


def main() -> Path:
    text = validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    print(text)
    return path


if __name__ == "__main__":
    main()
