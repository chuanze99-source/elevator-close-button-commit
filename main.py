#!/usr/bin/env python3
"""Write the elevator's one-line excuse to entry.txt.

The elevator's grudge is specific: the man from Floor 7 stabs the
Close button while holding the door for his dog. The punchline
lands late: one of us had to commit.

The grader runs this program and reads /output/entry.txt. For local
testing, set MAKEFUN_OUTPUT_DIR to a writable directory instead.
"""

import os
from pathlib import Path

LINE = (
    "I stopped between floors because Floor 7's man keeps stabbing my "
    "Close button while holding the door for his dog, and one of us "
    "had to commit."
)


def main() -> None:
    # The gate accepts one line of 1 to 160 characters, no links.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    assert "http" not in LINE and "@" not in LINE
    assert LINE.endswith(".")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
