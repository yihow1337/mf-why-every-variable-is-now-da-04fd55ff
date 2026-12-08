#!/usr/bin/env python3
"""Write the entry's one-liner to the output directory.

The artifact is a single line of UTF-8 text, byte-identical on every run.
"""

import os
import pathlib

LINE = (
    "One variable was already named data, and I never introduce a name "
    "collision, so the other 1,911 are now data2, which was free."
)

SOURCE =pathlib.Path(__file__).resolve().parent / "entry.txt"


def line() -> str:
    """The one-liner: from entry.txt when it ships alongside, else the constant."""
    try:
        text = SOURCE.read_text(encoding="utf-8").strip()
    except OSError:
        return LINE
    return text or LINE


def main() -> None:
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(line().encode("utf-8"))


if __name__ == "__main__":
    main()
