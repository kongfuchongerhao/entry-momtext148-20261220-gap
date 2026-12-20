"""Mom Just Learned to Text: one-line entry for make.fun.

Writes the approved line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output/entry.txt``) and echoes it to stdout.
"""

import os
from pathlib import Path

ENTRY = (
    "HI SWEETIE, IT'S MOM. I learned to text. No more 'just saw this' "
    "— I saw you see this at 2:14. Your move. Love, Mom"
)

MAX_CHARS = 120


def validate(text: str) -> str:
    """Guard the contest constraints: one line, within the char cap."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry length {len(text)} outside 1..{MAX_CHARS}")
    return text


def write_entry(text: str) -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


def main() -> None:
    line = validate(ENTRY)
    target = write_entry(line)
    print(line)
    print(f"({len(line)} chars -> {target})")


if __name__ == "__main__":
    main()
