#!/usr/bin/env python3
"""Write the make.fun entry text to the requested output folder."""

import os
import sys
from pathlib import Path

TEXT = (
    "I checked the price while the kettle boiled; the 4:00 ETF print read "
    "+$900M, and BTC closes Dec 11 at $102,400, above the $101,000 level."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280, "entry text must be 1 to 280 characters"
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        folder = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        folder = os.environ["OUTPUT_DIR"]
    else:
        folder = "/output"
    destination = Path(folder)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
