#!/usr/bin/env python3
"""Corgi Astronaut Slurping Ramen in Zero Gravity.

Writes the original 1024x1024 entry picture (entry.png, shipped beside
this file) to the grader output directory: $MAKEFUN_OUTPUT_DIR when set,
otherwise /output. Standard library only.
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
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
