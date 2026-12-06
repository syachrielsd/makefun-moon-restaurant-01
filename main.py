#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review — make.fun entry.

Writes the tournament-winning line (candidate #1 of 30, see candidates.md)
to entry.txt in the output directory.

Stdlib only, no network, no reads outside this script's own directory.
The entry text lives in this file so the graded run is deterministic and
byte-identical on every run.
"""

import os
from pathlib import Path

# Tournament winner, candidate #1 of 30 (202 chars after the revise pass, one sentence).
# Verdict (Two stars) + complaint (tasting menu of dust) + recommendation
# (bring your own air); the single comic turn is the bill itemizing the
# oxygen the diner breathed.
ENTRY = (
    "Two stars: the Earthrise from table 11 is the finest view in the "
    "solar system, the tasting menu is dust in seven textures, and "
    "the $2 million check itemized the oxygen I breathed, so bring your "
    "own air."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
