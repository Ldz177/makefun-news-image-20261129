#!/usr/bin/env python3
"""make.fun bounty: 'Sum up 29 November's world news in one image'.

Writes one image to /output/entry.png.

Design: the image itself is built at authoring time by generate.py
(Pillow) from the six verified 29 Nov 2026 stories and bundled here
as news.png. This program is stdlib-only and deterministic: it copies
those exact bytes to the output path, so two runs always write the
same bytes, with no network and no clock involved.

Usage:  python3 main.py
"""
import hashlib
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "news.png"


def main() -> None:
    data = SOURCE.read_bytes()
    # make.fun runs the program with /output mounted; fall back to a
    # local output/ directory when /output is not writable (local dev).
    candidates = [Path("/output/entry.png"), HERE / "output" / "entry.png"]
    written = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            written = target
            break
        except OSError:
            continue
    if written is None:
        raise SystemExit("could not write entry.png to any output path")
    print(f"wrote {written} ({len(data)} bytes, "
          f"sha256={hashlib.sha256(data).hexdigest()})")


if __name__ == "__main__":
    main()
