"""Emit the cold brew concentrate formula as a single short recipe."""

import os
from pathlib import Path

FORMULA = (
    "80g coffee, coarse like raw sugar, + 640g filtered water; stir, "
    "steep 12h at room temp, paper-strain. Dilute 1:2 over ice. "
    "Secret: a pinch of salt pre-strain erases bitterness."
)


def main() -> None:
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(FORMULA, encoding="utf-8")


if __name__ == "__main__":
    main()
