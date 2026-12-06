"""Entry program for the make.fun "News image 6 December" bounty.

Copies the rendered newspaper front page (news.png, shipped next to this
file) to $MAKEFUN_OUTPUT_DIR/entry.png (default /output).

Self-check (gate): the image must be a PNG of at most 1024x1024 pixels
and at most 1,048,576 bytes. The check result is printed to stderr and a
failed check exits non-zero before anything is written.

Standard library only. Python 3.13.
"""

import os
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIM = 1024


def png_dimensions(path):
    """Read width/height from a PNG IHDR chunk (no image library)."""
    with open(path, "rb") as fh:
        header = fh.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    if header[12:16] != b"IHDR":
        raise ValueError("missing IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "news.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")

    size = os.path.getsize(src)
    width, height = png_dimensions(src)
    print(
        f"gate: news.png {width}x{height}, {size} bytes",
        file=sys.stderr,
    )
    if size > MAX_BYTES:
        print(f"gate FAILED: size {size} > {MAX_BYTES}", file=sys.stderr)
        return 1
    if width > MAX_DIM or height > MAX_DIM:
        print(
            f"gate FAILED: dimensions {width}x{height} > {MAX_DIM}x{MAX_DIM}",
            file=sys.stderr,
        )
        return 1
    print("gate: OK", file=sys.stderr)

    os.makedirs(out_dir, exist_ok=True)
    with open(src, "rb") as fin, open(dst, "wb") as fout:
        fout.write(fin.read())
    print(f"wrote {dst}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
