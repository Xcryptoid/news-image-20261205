"""News Image, 5 December 2026: copy the pre-rendered entry.png to /output/entry.png.

Standard library only. The grader runs this with no network, a read-only
repository and a writable /output, so the program does no work beyond the copy.

The gate takes a whole PNG or JPEG of at most 1 MiB and 1024 by 1024 pixels;
entry.png is 1024 by 1024 and well under the byte cap, so the copy passes it.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png"
DST = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.png"


def main() -> int:
    if not SRC.is_file():
        print(f"entry.png missing beside {__file__}", file=sys.stderr)
        return 1
    DST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SRC, DST)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
