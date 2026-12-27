#!/usr/bin/env python3
"""One Image: The Cat Who Definitely Didn't Touch the Sofa — make.fun entry.

Pure Python standard library, no network. Copies the bundled
1024x1024 wordless illustration (innocent cat beside a shredded sofa)
to entry.jpg in the output directory (MAKEFUN_OUTPUT_DIR, default /output).
"""
import os
import shutil
from pathlib import Path


def main() -> int:
    src = Path(__file__).with_name("entry.jpg")
    # Fail loudly rather than emit an empty or missing image.
    assert src.is_file() and src.stat().st_size > 0
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.jpg")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
