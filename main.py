"""Entry program for news-image-20261205: writes /output/entry.png.

The image is rendered by draw_image.py and stored in this repository as
entry.png. This program is intentionally minimal and stdlib-only: it copies
the stored image to the output directory, so it runs identically twice
(byte-identical output, no network).
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        raise SystemExit("entry.png not found next to main.py")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
