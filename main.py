#!/usr/bin/env python3
"""Write my one-line excuse to entry.txt.

The confession lives in LINE below; this program just saves it, unchanged,
into whichever output folder the harness points at, so the judges read
exactly the line I wrote and nothing else.
"""

import os
from pathlib import Path

# The excuse after the excuse: three local-only crutches prod never got —
# a missing .env, a hand-seeded admin, and a cache older than the feature.
LINE = (
    "It works on my machine because prod is missing the .env file I swore "
    "I committed, the admin user I seeded by hand, and a cache I haven't "
    "cleared since March."
)


def save_line(folder):
    """Save LINE as entry.txt inside folder, readable by everyone."""
    # Bounty gate: one line of 1-200 characters, not whitespace-only.
    assert 1 <= len(LINE) <= 200, "line must be 1-200 characters"
    assert LINE.strip(), "line must not be whitespace only"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    target.chmod(0o644)
    return target


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    save_line(out_dir)


if __name__ == "__main__":
    main()
