"""Last Slice, One Line -- make.fun entry.

Writes one line, in the voice of the last slice of pizza nobody took,
to entry.txt inside the output directory.
"""

import os
from pathlib import Path

ENTRY = "Everyone said 'you take it' and pointed at me \u2014 so I survived pizza night on pure politeness."

MIN_LEN = 1
MAX_LEN = 140


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise SystemExit("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not MIN_LEN <= len(line) <= MAX_LEN:
        raise SystemExit(
            f"entry must be {MIN_LEN}-{MAX_LEN} characters, got {len(line)}"
        )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
