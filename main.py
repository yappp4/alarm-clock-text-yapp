# SPDX-License-Identifier: MIT
"""Write the 5 A.M. alarm-clock text for the make.fun text-off."""

import os
import stat
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

LINE = (
    "Good morning, it's 5:00 A.M. \u2014 your dreams have been evicted "
    "after 7 hours, and I'm keeping the security deposit."
)


def output_path() -> Path:
    """Resolve the entry file from the environment, never the cwd."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    """Validate the line against the gate, then write it readably."""
    assert 1 <= len(LINE) <= 140, "line must fit the 140-character gate"
    assert LINE.endswith("."), "line must end with a period"
    assert "\n" not in LINE, "line must stay a single text message"
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
