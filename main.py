#!/usr/bin/env python3
"""make.fun entry for news-image-20261203: 'The World in One Day'.

The image was composed in this session with compose.py (PIL, all text
drawn by code) from four text-free news illustrations. Running this
program deterministically copies that exact entry.png to /output,
so two runs produce byte-identical output.
"""
import os, shutil

def main():
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    dst_dir = "/output"
    os.makedirs(dst_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(dst_dir, "entry.png"))

if __name__ == "__main__":
    main()
