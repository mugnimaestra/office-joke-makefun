#!/usr/bin/env python3
"""Entry for make.fun The One-Sentence Office Joke-Off."""

import os
from pathlib import Path

MAX_CHARS = 199

JOKE = (
    'My coworker set his Slack status to "In a quick sync" two years ago, '
    "and nobody dares check if he quit or made VP."
)


def validate_joke(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("Joke text must not be empty.")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Joke must be a single line.")
    if not (1 <= len(cleaned) <= MAX_CHARS):
        raise ValueError(f"Joke length {len(cleaned)} exceeds {MAX_CHARS} characters.")
    if not cleaned.endswith("."):
        raise ValueError("Joke must end with a period.")
    if ". " in cleaned or "! " in cleaned or "? " in cleaned:
        raise ValueError("Joke must be a single sentence.")
    return cleaned


def resolve_output_path() -> Path:
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
        or os.environ.get("OUTPUT_DIR", "").strip()
        or "/output"
    )
    return Path(output_dir) / "entry.txt"


def main() -> None:
    text = validate_joke(JOKE)
    payload = text.encode("utf-8")
    out_path = resolve_output_path()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(payload)


if __name__ == "__main__":
    main()
