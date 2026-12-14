"""Alarm clock excuse entry.

Writes one line, in the clock's own voice, to the output directory
named by MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os
from pathlib import Path

LINE = (
    "I skipped 7:00 to negotiate with your pillow, who brought 214 "
    "signatures; we won weekends, your left shoe, and custody of the "
    "snooze button \u2014 you're the guest here now."
)


def resolve_output_dir() -> Path:
    """Output dir from the environment, never relative to the cwd."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
