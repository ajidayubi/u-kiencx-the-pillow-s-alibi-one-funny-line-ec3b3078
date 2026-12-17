#!/usr/bin/env python3
"""The pillow gives its alibi: it was never the negotiator.

The alarm did the bargaining, three snoozes deep, and the pillow
was only the collateral left under a sleeping head.  One line,
written exactly the same way on every run.
"""

import os
from pathlib import Path

ALIBI = (
    "I didn't make you late \u2014 you bargained with the alarm "
    "three times and put my feathers up as collateral."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only whitespace.
    assert 1 <= len(ALIBI) <= 160 and ALIBI.strip()
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(ALIBI + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
