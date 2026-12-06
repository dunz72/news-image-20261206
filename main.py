#!/usr/bin/env python3
"""news-image-20261206: hand the pre-rendered entry.png to the grader.

The picture itself was drawn locally while building (PIL) and ships in this
repository as entry.png. This program does no drawing at all: it only copies
that file into the output directory, after checking it is a real PNG, fits
the 1 MiB cap, and matches the SHA-256 recorded below. It also reads
entry.txt, the one-line summary of the day, and refuses to run if that file
is missing or empty. Standard library only.
"""
import hashlib
import os
import sys

EXPECTED_SHA256 = (
    "ccdec847041e7333291e07a7227bc89060c938a85ec064ed21fe0252acbe0d19"
)
MAX_BYTES = 1048576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def die(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    try:
        with open(source, "rb") as handle:
            data = handle.read()
    except OSError as exc:
        die("cannot read entry.png: " + str(exc))
    if not data.startswith(PNG_SIGNATURE):
        die("entry.png is not a PNG file")
    if len(data) < 33 or data[12:16] != b"IHDR":
        die("entry.png has no IHDR chunk")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > 1024 or height > 1024:
        die("entry.png is %dx%d, over the 1024x1024 cap" % (width, height))
    if width != 1024 or height != 1024:
        die("entry.png is %dx%d, expected 1024x1024" % (width, height))
    if len(data) > MAX_BYTES:
        die("entry.png is %d bytes, over the 1048576 cap" % len(data))
    if not data.endswith(b"IEND\xaeB`\x82"):
        die("entry.png is truncated: no IEND trailer")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        die("entry.png SHA-256 mismatch: got " + digest)
    summary_path = os.path.join(here, "entry.txt")
    try:
        with open(summary_path, "r", encoding="utf-8") as handle:
            summary = handle.read().strip()
    except OSError as exc:
        die("cannot read entry.txt: " + str(exc))
    if not summary:
        die("entry.txt is empty")
    if "6 December 2026" not in summary:
        die("entry.txt does not name the day (6 December 2026)")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(target, "wb") as handle:
        handle.write(data)
    print("wrote %s (%d bytes, sha256 %s)" % (target, len(data), digest))
    print("day: " + summary)


if __name__ == "__main__":
    main()
