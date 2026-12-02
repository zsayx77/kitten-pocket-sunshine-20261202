"""Kitten Pocket Sunshine - entry runner.

Copies the validated entry image (entry.png) to /output/entry.png.
Standard library only: no network access, no third-party packages.
"""

import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_WIDTH = 1024
MAX_HEIGHT = 1024
MAX_FILE_SIZE = 1048576  # 1 MiB


def validate_png(path):
    """Validate that *path* is a PNG within the size limits.

    Returns (width, height). Raises ValueError with a clear message
    when the file is not a valid PNG or exceeds the limits.
    """
    size = os.path.getsize(path)
    if size > MAX_FILE_SIZE:
        raise ValueError(
            "file too large: %d bytes exceeds %d bytes" % (size, MAX_FILE_SIZE)
        )
    with open(path, "rb") as handle:
        header = handle.read(8)
        if header != PNG_SIGNATURE:
            raise ValueError("not a PNG file: bad 8-byte signature")
        chunk_header = handle.read(8)
        if len(chunk_header) < 8:
            raise ValueError("not a PNG file: truncated before IHDR")
        length, chunk_type = struct.unpack(">I4s", chunk_header)
        if chunk_type != b"IHDR" or length != 13:
            raise ValueError("not a PNG file: first chunk is not IHDR")
        ihdr = handle.read(13)
        if len(ihdr) < 13:
            raise ValueError("not a PNG file: truncated IHDR")
        width, height = struct.unpack(">II", ihdr[:8])
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        raise ValueError(
            "image too large: %dx%d exceeds %dx%d"
            % (width, height, MAX_WIDTH, MAX_HEIGHT)
        )
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    width, height = validate_png(source)
    size = os.path.getsize(source)
    os.makedirs("/output", exist_ok=True)
    destination = "/output/entry.png"
    shutil.copyfile(source, destination)
    out_width, out_height = validate_png(destination)
    print(
        "entry.png copied to /output/entry.png: %d bytes, %dx%d"
        % (size, out_width, out_height)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
