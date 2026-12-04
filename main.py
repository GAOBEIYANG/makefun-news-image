#!/usr/bin/env python3
"""make.fun entry: "Sum up 4 December's world news in one image".

Copies the committed poster asset (entry.png, next to this file) to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output). Standard library only,
no network, deterministic output bytes on every run.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
