#!/usr/bin/env python3
"""Last Bowl Before Closing — entry for make.fun "Eight Arms, One Ramen Pot".

A coral-red octopus chef in a hachimaki runs a tiny late-night ramen
kitchen alone: eight arms lift noodles, ladle broth, place the egg,
sprinkle spring onions, taste, wipe the counter and slide bowls across
to a waiting cat, while rain streaks the blue window behind the warm
lantern light.

The illustration (entry.png, 1024x1024) ships in this repository. This
program validates it against the contest gate (a whole PNG, exactly
1024x1024, at most 1 MiB) and copies it to /output/entry.png.
Standard library only, so it runs in the sealed grading sandbox where
nothing is installed.
"""

import os
import shutil
import struct
import sys

TITLE = "Last Bowl Before Closing"
EXPECTED_SIZE = 1024
MAX_BYTES = 1_048_576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def source_image():
    """Locate entry.png next to this file, falling back to the cwd."""
    here = os.path.dirname(os.path.abspath(__file__))
    candidate = os.path.join(here, "entry.png")
    if os.path.isfile(candidate):
        return candidate
    return os.path.join(os.getcwd(), "entry.png")


def check_png(path):
    """Return (width, height) if path is a gate-valid PNG, else raise."""
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes, gate allows 1..{MAX_BYTES}")
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or not header.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png does not start with a PNG signature")
    if header[12:16] != b"IHDR":
        raise ValueError("entry.png first chunk is not IHDR")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_SIZE, EXPECTED_SIZE):
        raise ValueError(f"entry.png is {width}x{height}, gate wants 1024x1024")
    return width, height


def main():
    src = source_image()
    if not os.path.isfile(src):
        print(f"missing {src}", file=sys.stderr)
        return 1
    try:
        width, height = check_png(src)
    except ValueError as error:
        print(str(error), file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    written = os.path.getsize("/output/entry.png")
    print(f"{TITLE}: wrote /output/entry.png "
          f"({width}x{height} PNG, {written} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
