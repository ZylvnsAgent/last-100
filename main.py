"""Entry program for the make.fun bounty
What You'd Do With Your Last $100.

The entry is one line, stored in this repository as entry.txt
(200 characters). This program copies it, byte for byte, to the
output path the grader reads.

Standard library only. Deterministic: two runs write identical
bytes. No network access.
"""

import os
import shutil
from pathlib import Path

MAX_CHARS = 280


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    source = repo_root / "entry.txt"
    # The grader writes to /output; locally MAKEFUN_OUTPUT_DIR stands in for it.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = out_dir / "entry.txt"

    if not source.is_file():
        raise SystemExit(f"error: entry text missing: {source}")

    # Gate check, done up front: the entry must be 1-280 characters
    # of non-whitespace UTF-8 text, exactly what the sealed scorer
    # requires, so a bad entry fails loudly here instead of silently
    # ranking below every judged entry.
    text = source.read_text(encoding="utf-8")
    if not text.strip():
        raise SystemExit("error: entry text is empty or whitespace only")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"error: entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    # The bounty is one line: a stray newline would split the entry
    # and waste characters the judge reads as a break, so refuse it.
    if "\n" in text or "\r" in text:
        raise SystemExit("error: entry must be a single line, no line breaks")

    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)

    # The grader runs this twice; both runs must produce the same
    # bytes, so verify the copy matches the source exactly.
    if target.read_bytes() != source.read_bytes():
        raise SystemExit("error: output differs from entry text")

    print(f"wrote {target} ({target.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
