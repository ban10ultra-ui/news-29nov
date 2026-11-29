"""News image entry: copies the pre-rendered summary image to /output/entry.png.

The image (entry.png, beside this file) sums up the world news of
Sunday 29 November 2026 in six stories. The program only copies it:
no network, no randomness, so both runs write identical bytes.
"""

import binascii
import os
import struct

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

OUTPUT_PATHS = [
    os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output", "entry.png"),
    os.path.join("output", "entry.png"),
]


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def validate_png(data):
    """The competition gate: a whole PNG, at most 1 MiB and 1024x1024."""
    if len(data) > MAX_BYTES:
        raise ValueError(f"image is {len(data)} bytes, over the 1 MiB limit")
    if not data.startswith(PNG_MAGIC):
        raise ValueError("entry.png is not a PNG file")
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError("entry.png has no PNG header")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > MAX_WIDTH or height > MAX_HEIGHT:
        raise ValueError(f"image is {width}x{height}, over the 1024x1024 limit")
    return width, height


def verify_crcs(data):
    """The competition gate requires a whole PNG: every chunk's CRC32
    must match. A corrupt entry.png fails here instead of at the gate."""
    pos = 8  # skip the PNG signature
    while pos + 8 <= len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        chunk_type = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            raise ValueError(f"PNG chunk {chunk_type!r} is truncated")
        stored_crc = struct.unpack(">I", data[end - 4:end])[0]
        actual_crc = binascii.crc32(chunk_type + data[pos + 8:end - 4]) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            raise ValueError(f"PNG chunk {chunk_type!r} has a bad CRC")
        pos = end
        if chunk_type == b"IEND":
            break
    if pos != len(data):
        raise ValueError("trailing bytes after the PNG IEND chunk")


def main():
    with open(SOURCE, "rb") as f:
        data = f.read()
    width, height = validate_png(data)
    verify_crcs(data)
    written = None
    for path in OUTPUT_PATHS:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "wb") as f:
                f.write(data)
            written = path
            break
        except OSError:
            continue
    if written is None:
        raise OSError("could not write entry.png to any output path")
    # Read back and confirm the written bytes match the source exactly.
    with open(written, "rb") as f:
        written_data = f.read()
    if written_data != data:
        raise ValueError("written output does not match entry.png")
    print(f"wrote {written}: {width}x{height}, {len(data)} bytes")


if __name__ == "__main__":
    main()
