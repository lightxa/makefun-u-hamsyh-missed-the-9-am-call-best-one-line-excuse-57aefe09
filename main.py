#!/usr/bin/env python3
"""Write one believable, funny excuse for missing the 9 AM call."""

from pathlib import Path

ENTRY = (
    "Sorry I missed the 9am call \u2014 the bathroom door handle came off "
    "in my hand, locking me in wearing only a towel."
)
FALLBACK = "Sorry I missed the 9am call: I got locked in my bathroom."
MAX_CHARS = 120


def validated(text: str) -> str:
    """Return text only if it is a single non-empty line within the cap."""
    cleaned = " ".join(text.split())
    if not cleaned or len(cleaned) > MAX_CHARS:
        return FALLBACK
    return cleaned


def main() -> None:
    text = validated(ENTRY)
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(text + "\n", encoding="utf-8")
    except OSError:
        local = Path("entry.txt")
        local.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
