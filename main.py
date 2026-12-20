"""Mom Just Learned to Text — make.fun one-line entry.

Emits the approved line to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``/output/entry.txt``) and mirrors it on stdout.
Diagnostics go to stderr so stdout carries the entry alone.
"""

import os
import sys
from pathlib import Path

# Approved entry, verbatim. Single literal on purpose: no implicit
# concatenation, so a byte-for-byte diff against the approved text
# is trivial.
ENTRY = "HI SWEETIE, IT'S MOM. I learned to text. No more 'just saw this' — I saw you see this at 2:14. Your move. Love, Mom"

MAX_CHARS = 120


def check(text: str) -> str:
    """Enforce the contest shape: one line, no padding, within cap."""
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    return text


def output_path() -> Path:
    """Resolve where entry.txt lands, honouring MAKEFUN_OUTPUT_DIR."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def emit(text: str, target: Path) -> None:
    """Write atomically: temp file in the same dir, then os.replace,
    so a killed run never leaves a truncated entry.txt behind."""
    target.parent.mkdir(parents=True, exist_ok=True)
    staging = target.with_suffix(".txt.tmp")
    staging.write_text(text + "\n", encoding="utf-8")
    os.replace(staging, target)


def main() -> int:
    line = check(ENTRY)
    target = output_path()
    emit(line, target)
    print(line)
    print(f"[{len(line)}/{MAX_CHARS} chars -> {target}]", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
