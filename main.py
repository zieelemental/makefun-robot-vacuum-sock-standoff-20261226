#!/usr/bin/env python3
"""Copy the bundled entry image to /output/entry.png.

Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

CHUNK_SIZE = 64 * 1024


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.png"
    # Default destination is /output (the Make.fun runtime contract);
    # OUTPUT_DIR only exists so local verification can use a temp folder.
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination = output_dir / "entry.png"
    destination.parent.mkdir(parents=True, exist_ok=True)
    # Chunked byte-for-byte copy: output is identical on every run.
    with source.open("rb") as src, destination.open("wb") as dst:
        while True:
            chunk = src.read(CHUNK_SIZE)
            if not chunk:
                break
            dst.write(chunk)


if __name__ == "__main__":
    main()
