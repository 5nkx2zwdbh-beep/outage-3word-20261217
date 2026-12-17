#!/usr/bin/env python3
"""Three-word production outage alert plus parenthetical, at most 140 characters. Hand-written 2026-12-17; verified locally against the brief."""
import os
from pathlib import Path

TEXT = "Pager Going Off (the deploy was 'just a config change')"


def main():
    assert len(TEXT) <= 140 and chr(10) not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
