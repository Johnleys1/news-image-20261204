"""Copy the pre-drawn front page to the grader's output directory.

Standard library only: the image is shipped in the repository and this
program just places it where the harness expects it.
"""
import os
import shutil
from pathlib import Path


def main():
    src = Path(__file__).resolve().parent / "entry.png"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out / "entry.png")


if __name__ == "__main__":
    main()
