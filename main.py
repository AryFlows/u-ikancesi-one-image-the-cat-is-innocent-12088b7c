#!/usr/bin/env python3
"""The Cat Is Innocent: copy the pre-rendered picture to the output dir.

The image (innocent.png, 1024x1024) was rendered offline with Pillow by
render.py; this runner is pure standard library so it works in the
grader's stock Python image. It never removes the output directory
itself (that can be a mounted volume); it only writes entry.png.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "innocent.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    size = os.path.getsize(dest)
    if size > 1024 * 1024:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB gate")
    print(f"wrote {dest} ({size} bytes)")


if __name__ == "__main__":
    main()
