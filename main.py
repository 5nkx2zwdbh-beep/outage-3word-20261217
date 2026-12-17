#!/usr/bin/env python3
"""The Funniest Three-Word Production Outage Alert.

Brief: a single line, at most 140 characters - a hilarious
three-word production outage alert followed by a brief
parenthetical reason. Form first, then the sharpest laugh.
Hand-written 2026-12-17; length verified locally (55 chars).
"""
import os
from pathlib import Path

TEXT = "Pager Going Off (the deploy was 'just a config change')"


def main():
    assert len(TEXT) <= 140, len(TEXT)
    assert "\n" not in TEXT
    assert TEXT.split("(")[0].split().__len__() == 3
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)  # it was just a config change


if __name__ == "__main__":
    main()
