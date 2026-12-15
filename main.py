# SPDX-License-Identifier: MIT
"""Write one warning label for Monday to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "WARNING: Contents under pressure: 47 unread emails, "
    "three 'quick syncs,' and no weekend remaining. Do not shake before coffee."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
