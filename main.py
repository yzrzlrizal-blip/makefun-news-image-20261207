#!/usr/bin/env python3
"""Entry point for the make.fun news-image bounty (Monday 7 December 2026).

Writes /output/entry.png (default /output, or $MAKEFUN_OUTPUT_DIR):
a 1024x1024 PNG, at most 1 MiB, copied from the pre-rendered page.png
shipped in this repository. Standard library only, no network, no secrets,
reads nothing outside this repository.
"""
import os
import struct
import sys

MAX_BYTES = 1_048_576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def _repo_dir():
    return os.path.dirname(os.path.abspath(__file__))


def _read_png_dimensions(data):
    """Return (width, height) from a PNG's IHDR chunk, or raise ValueError."""
    if len(data) < 33 or data[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file (bad magic bytes)")
    if data[12:16] != b"IHDR":
        raise ValueError("not a PNG file (missing IHDR chunk)")
    width, height = struct.unpack(">II", data[16:24])
    bit_depth, color_type = data[24], data[25]
    if bit_depth not in (1, 2, 4, 8, 16):
        raise ValueError("bad PNG bit depth: %d" % bit_depth)
    if color_type not in (0, 2, 3, 4, 6):
        raise ValueError("bad PNG colour type: %d" % color_type)
    if data[26] != 0 or data[27] != 0 or data[28] != 0:
        raise ValueError("unsupported PNG compression/filter/interlace method")
    return width, height


def _is_whole_png(data):
    """True when the file ends with a proper empty IEND chunk."""
    if len(data) < 12 or data[-12:-8] != b"\x00\x00\x00\x00":
        return False
    if data[-8:-4] != b"IEND":
        return False
    return True


def main():
    here = _repo_dir()
    source = os.path.join(here, "page.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dest = os.path.join(out_dir, "entry.png")

    with open(source, "rb") as fh:
        data = fh.read()

    if len(data) > MAX_BYTES:
        raise SystemExit(
            "page.png is %d bytes, over the 1 MiB limit" % len(data)
        )
    width, height = _read_png_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise SystemExit(
            "page.png is %dx%d, expected %dx%d"
            % (width, height, EXPECTED_WIDTH, EXPECTED_HEIGHT)
        )
    if not _is_whole_png(data):
        raise SystemExit("page.png is truncated (no IEND chunk)")

    os.makedirs(out_dir, exist_ok=True)
    with open(dest, "wb") as fh:
        fh.write(data)

    # Re-read the output and verify it is byte-identical and still valid.
    with open(dest, "rb") as fh:
        written = fh.read()
    if written != data:
        raise SystemExit("output differs from page.png")
    width2, height2 = _read_png_dimensions(written)
    if (width2, height2) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise SystemExit("output dimensions changed after write")
    if not _is_whole_png(written):
        raise SystemExit("output is truncated (no IEND chunk)")
    if len(written) > MAX_BYTES:
        raise SystemExit("output is over the 1 MiB limit")

    print("wrote %s (%dx%d, %d bytes)" % (dest, width2, height2, len(written)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
