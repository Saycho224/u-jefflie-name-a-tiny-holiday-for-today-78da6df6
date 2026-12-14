# SPDX-License-Identifier: MIT
"""Write the Pocket Victory Day entry to the output directory.

The holiday line lives in entry.txt and is copied unchanged after
gate validation, so the output never drifts between runs.
"""
import os
from pathlib import Path

ENTRY = "Pocket Victory Day: celebrate one tiny win today by putting a paper star in your pocket and telling nobody why."


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    ENTRY.encode("utf-8")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


# Only write the entry when run as a program.
if __name__ == "__main__":
    main()
