#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes the one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
(or ./output/entry.txt when the variable is unset).
"""

import os
from pathlib import Path

ENTRY = (
    "I read your three paragraphs twice, got emotional, then dropped my phone "
    "face-first onto the keyboard \u2014 'k' is the key it landed on."
)


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, over the 280 limit"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass  # /output is a root-owned mount in the grader; chmod fails there
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
