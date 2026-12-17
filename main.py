import os
from pathlib import Path

RECIPE = (
    "100g coarse coffee (sea-salt grind) + 800g cold water (1:8) in jar; "
    "stir, lid, fridge 16h. Filter twice, chill. Dilute 1:2 with "
    "water/milk. Secret: never squeeze the grounds."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
