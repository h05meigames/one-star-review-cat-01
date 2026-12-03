#!/usr/bin/env python3
"""One-Star Review, Written by the Cat -- make.fun entry.

Writes one short one-star review, in the voice of a house cat, of its
owner's work-from-home setup, to /output/entry.txt.

The review is a fixed, original text: the program is deterministic by
design, so every run produces the same bytes.
"""

import os
from pathlib import Path

REVIEW = (
    "One star. He turned my lap into a desk, types through my naps, "
    "and takes calls instead of petting me. Treats, now."
)


def output_path() -> Path:
    """The grader's output path, falling back to a local dir if /output
    is not writable (local testing only; the sandbox provides /output)."""
    out_dir = Path("/output")
    if not (out_dir.is_dir() and os.access(out_dir, os.W_OK)):
        out_dir = Path("output")
    return out_dir / "entry.txt"


def main() -> None:
    out = output_path()
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
