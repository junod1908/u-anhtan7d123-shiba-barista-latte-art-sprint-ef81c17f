#!/usr/bin/env python3
"""Rosetta and Roast — a Shiba barista nailing the pour.

Entry for the make.fun bounty "Shiba Barista Latte Art Sprint".
Copies the bundled artwork (assets/entry.png, 1024x1024, under the
1 MiB gate) to /output/entry.png, falling back to ./output/entry.png
when /output is not writable (local test runs).
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARTWORK = HERE / "assets" / "entry.png"


def output_path() -> Path:
    """Return the entry path, preferring the harness /output directory."""
    root = Path("/output")
    try:
        root.mkdir(parents=True, exist_ok=True)
        probe = root / ".write-probe"
        probe.write_bytes(b"ok")
        probe.unlink()
        return root / "entry.png"
    except OSError:
        local = Path(os.environ.get("ENTRY_OUTPUT_DIR", "output"))
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.png"


def main() -> None:
    # Gate check, verified locally: 1024x1024 artwork, 239,092 bytes.
    data = ARTWORK.read_bytes()
    assert 0 < len(data) <= 1_048_576, len(data)
    path = output_path()
    shutil.copyfile(ARTWORK, path)
    print(f"wrote {len(data)} bytes to {path}")


if __name__ == "__main__":
    main()
