#!/usr/bin/env python3
"""Write the one-line entry for the make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "I do the same job every night: pull the water up, let it go, and get called romantic for it. Nobody pays the ocean."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        output_dir_name = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        output_dir_name = os.environ.get("OUTPUT_DIR", "/output")
    output_dir = Path(output_dir_name)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
