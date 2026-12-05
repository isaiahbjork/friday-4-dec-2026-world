"""Entry program: writes the page to /output/entry.png (or $MAKEFUN_OUTPUT_DIR/entry.png).

The page itself is built ahead of time by build.py; this program needs no network."""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
LIMIT = 1048576  # the gate's byte cap


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    src = os.path.join(HERE, "page.png")
    if os.path.getsize(src) > LIMIT:
        print("warning: page.png is over the gate's 1 MiB cap")
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
