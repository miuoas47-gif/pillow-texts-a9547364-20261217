#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight — a one-line make.fun entry.

Candidate lines considered while drafting:
  - Please stop flipping me for the cool side. That was my last nerve.
  - You drool, snore, and confess secrets to me nightly. Fluff me, or I start a podcast.
  - Day 312 of holding your head together. A raise, or at least a mint, would be nice.
  - I've absorbed your drool, tears, and 3 a.m. secrets. Fluff me and nobody gets hurt.
  - Stop punching me into shape. I have feelings, mostly flat ones.
"""

import os
from pathlib import Path

LINE = "I've heard every 3 a.m. secret you've whispered into me. Fluff me, or I start a podcast."


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    fallback = Path("/output")
    try:
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback
    except OSError:
        return Path.cwd()


def main() -> int:
    assert len(LINE) <= 140 and LINE.endswith(".") and "\n" not in LINE
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
