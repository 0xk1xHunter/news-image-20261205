#!/usr/bin/env python3
"""The World Today - Saturday 5 December 2026.

Entry for the make.fun bounty news-image-20261205: sum up 5 December's
world news in one image.

The front page is shipped pre-rendered as entry.png next to this file.
This script copies it to /output/entry.png. Standard library only, no
network, no randomness, deterministic output.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
TARGET = "/output/entry.png"


def main():
    # Write the graded output FIRST. In the grader sandbox the repo is
    # read-only and the working directory is /, so /output is the only
    # place we may write.
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)

    # Best-effort extra copy to /tmp (useful when run locally).
    # Never allowed to break the graded output above.
    try:
        shutil.copyfile(SOURCE, "/tmp/entry-local.png")
    except OSError:
        pass

    print("wrote", TARGET)
    return 0


if __name__ == "__main__":
    sys.exit(main())
