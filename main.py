#!/usr/bin/env python3
"""Copy the pre-rendered entry image to the grader output directory.

The image is rendered at build time by gen.py (Pillow). This program is
standard-library only on purpose: the grader runs with no third-party
packages installed, so it must not import PIL, numpy or anything else.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")  # pre-rendered by gen.py
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")  # the file the judge reads
    shutil.copyfile(src, dst)  # byte-for-byte copy, no re-encoding


if __name__ == "__main__":
    main()
