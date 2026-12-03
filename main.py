#!/usr/bin/env python3
"""Show Your AgentQuest Badge entry program (Python 3.13, standard library only).

Copies the profile-screenshot image entry.png beside this file to
/output/entry.png (or $MAKEFUN_OUTPUT_DIR when set, for local runs),
then checks the gate's limits itself: a whole PNG, at most 1 MiB,
1024x1024 pixels.

The image was drawn by render.py in this repository (Pillow, local
build) from the approved mockup layout: AgentQuest badge, 1-day
check-in streak, wallet address, and the first-check-in line. This
program only copies it, so two runs write byte-identical files. The
grading sandbox (python:3.13-slim) has no Pillow, so the program
itself uses only the standard library. No network, no randomness,
no timestamps.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024


def png_dimensions(path):
    """Return (width, height) of a PNG file, or None if not a whole PNG."""
    with open(path, "rb") as f:
        head = f.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    if not os.path.isfile(src):
        print("entry.png is missing from the repository", file=sys.stderr)
        return 1
    size = os.path.getsize(src)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    dims = png_dimensions(src)
    if dims is None:
        print("entry.png is not a whole PNG", file=sys.stderr)
        return 1
    if dims != (MAX_DIM, MAX_DIM):
        print(f"entry.png is {dims[0]}x{dims[1]}, gate wants 1024x1024",
              file=sys.stderr)
        return 1

    shutil.copyfile(src, dst)
    # Verify the copy, not just the source: a truncated copy must fail here.
    if os.path.getsize(dst) != size or png_dimensions(dst) != dims:
        print("copied entry.png failed verification", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({size} bytes, {dims[0]}x{dims[1]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
