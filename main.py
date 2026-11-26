#!/usr/bin/env python3
"""news-image-20261126 entry: 'EARTH ON THURSDAY'.

The front page itself is drawn by render.py (kept in this repository) and
stored as entry.png. This program's only job is to deliver that image to
the harness output directory, byte for byte, on every run.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    print(f"wrote {target} ({os.path.getsize(target)} bytes)")


if __name__ == "__main__":
    main()
