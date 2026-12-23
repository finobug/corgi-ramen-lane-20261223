#!/usr/bin/env python3
"""Corgi Astronaut Slurping Ramen in Zero Gravity.

Writes the original 1024x1024 entry picture (entry.png, shipped beside
this file) to the grader output directory: $MAKEFUN_OUTPUT_DIR when set,
otherwise /output. Standard library only.
"""
import binascii
import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024  # 1 MiB


def validate_png(path: str) -> None:
    """Raise ValueError unless *path* is a 1024x1024 PNG of at most 1 MiB.

    Checks the 8-byte PNG signature, that the first chunk is a well-formed
    IHDR (length 13, CRC matches), and that its width/height are exactly
    1024x1024, so a truncated, swapped, or oversized picture fails loudly
    here instead of silently reaching the grader.
    """
    size = os.path.getsize(path)
    if size == 0:
        raise ValueError(f"{path} is empty")
    if size > MAX_BYTES:
        raise ValueError(f"{path} is {size} bytes, over the 1 MiB limit")
    with open(path, "rb") as fh:
        header = fh.read(8 + 4 + 4 + 13 + 4)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        raise ValueError(f"{path} does not start with the PNG signature")
    ihdr_len = struct.unpack(">I", header[8:12])[0]
    ihdr_type = header[12:16]
    if ihdr_type != b"IHDR" or ihdr_len != 13:
        raise ValueError(f"{path} first chunk is not a 13-byte IHDR")
    ihdr_data = header[16:29]
    stored_crc = struct.unpack(">I", header[29:33])[0]
    if binascii.crc32(ihdr_type + ihdr_data) & 0xFFFFFFFF != stored_crc:
        raise ValueError(f"{path} IHDR CRC mismatch (file corrupt)")
    width, height = struct.unpack(">II", ihdr_data[:8])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"{path} is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    try:
        validate_png(src)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
