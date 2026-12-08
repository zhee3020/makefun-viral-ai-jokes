#!/usr/bin/env python3
"""Entry for make.fun 'Viral AI One-Line Jokes'.

Writes one AI joke to entry.txt (gate: UTF-8, 1-280 chars).
"""
import os

ENTRY = (
    "I asked my AI for a joke about AI, and it just printed my search "
    "history and said, 'You first.'"
)


def validate(text: str) -> None:
    """Gate check: non-blank UTF-8 text of at most 280 characters."""
    assert text.strip() and len(text) <= 280, f"gate: {len(text)} chars"


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
