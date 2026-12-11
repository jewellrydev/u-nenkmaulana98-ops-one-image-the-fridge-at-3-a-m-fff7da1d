#!/usr/bin/env python3
"""The Fridge at 3 A.M. — one image entry.

The last slice of chocolate cake is on trial in the fridge light.
The cheese judge bangs his gavel with frosting smeared on his chin,
the ketchup witness points, the eggs gasp as the jury, and the milk
carton who was supposed to stand guard has fallen asleep on duty.
A pickle in a bathrobe, broccoli in curlers, spaghetti in sunglasses,
a nervous yogurt and a lemon fan watch from the shelf below, while
the butter hides behind the lettuce. The clock says exactly three.

This program hands the finished artwork to the harness: it copies
art.png (1024x1024, under the 1 MiB cap) to /output/entry.png and
verifies the bytes it wrote before exiting.
"""

import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "art.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def main() -> int:
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    if not data.startswith(PNG_MAGIC):
        print("art.png is not a PNG", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"art.png is {len(data)} bytes, over the 1 MiB cap", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])  # IHDR dimensions
    if width > 1024 or height > 1024:
        print(f"art.png is {width}x{height}, over the 1024 cap", file=sys.stderr)
        return 1
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    with open(DEST, "rb") as fh:
        written = fh.read()
    if hashlib.sha256(written).digest() != hashlib.sha256(data).digest():
        print("written entry.png does not match art.png", file=sys.stderr)
        return 1
    print(f"wrote {DEST} ({len(written)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
