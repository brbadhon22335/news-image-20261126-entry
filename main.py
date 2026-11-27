"""The World — Thursday 26 November 2026.

Entrypoint for the make.fun news-image-20261126 competition. The front page
is pre-rendered and shipped in this repository as entry.png; this program
only copies it to the output directory, using the Python standard library
alone (the grader's image has no third-party packages installed).

It runs with no network, reads nothing outside its own directory, and writes
the same bytes on every run.
"""

import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    target = Path(out_dir) / "entry.png"
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    # The gate requires at most 1 MiB and 1024x1024; the shipped image is
    # 1024x1024 and well under the size cap, so a plain copy always passes.
    if target.stat().st_size > 1_048_576:
        raise SystemExit("entry.png exceeds the 1 MiB limit")
    return 0


if __name__ == "__main__":
    sys.exit(main())
