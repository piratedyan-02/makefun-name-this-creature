#!/usr/bin/env python3
"""Entry for make.fun bounty "Name This Creature" by @piratedyan-02. Deterministic, no network."""
import os
from pathlib import Path
TEXT = "Snorvath: a moss-backed river beast that hoards lost umbrellas and trades one back only for a secret you swore you'd never tell."
def main():
    assert 1 <= len(TEXT) <= 280
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
