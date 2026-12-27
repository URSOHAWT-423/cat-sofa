#!/usr/bin/env python3
"""One Image: The Cat Who Definitely Didn't Touch the Sofa — make.fun entry.

Pure Python standard library, no network. Copies the bundled
1024x1024 wordless illustration (innocent cat beside a shredded sofa)
to entry.jpg in the output directory (MAKEFUN_OUTPUT_DIR, default /output).
"""
import os
import shutil
from pathlib import Path


def validate_source(src: Path) -> None:
    """Fail loudly rather than emit an empty, missing, or non-JPEG image."""
    if not src.is_file():
        raise FileNotFoundError(f"bundled image not found: {src.name}")
    if src.stat().st_size == 0:
        raise ValueError("bundled image is empty")
    with src.open("rb") as fh:
        if fh.read(3) != b"\xff\xd8\xff":  # JPEG start-of-image marker
            raise ValueError("bundled image is not a JPEG")


def main() -> int:
    src = Path(__file__).with_name("entry.jpg")
    validate_source(src)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.jpg")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
