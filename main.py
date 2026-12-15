"""Today's running-late excuse, as a single line (96 of 200 chars)."""

import os
from pathlib import Path

SETUP = "I'm late because my house keys staged a protest "
PAYOFF = "in the couch cushions and demanded weekends off."


def main() -> None:
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(SETUP + PAYOFF, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
