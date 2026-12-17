#!/usr/bin/env python3
"""Write a short original DIY perfume recipe inspired by Libre's notes."""
import os
from pathlib import Path

RECIPE = """Libre-Inspired Kitchen Perfume - one 30.0g bottle
Top: lavender oil 0.90g, mandarin oil 0.60g, blackcurrant bud (10% dilution) 0.30g, petitgrain oil 0.45g.
Heart: lavender oil 0.45g, orange blossom (10%) 0.75g, jasmine (10%) 0.45g.
Base: musk (synthetic white-musk accord, 10%) 0.30g, vanilla (10%) 0.45g, cedar oil 0.30g, ambergris (synthetic ambroxan accord, 10%) 0.15g.
Perfumer's alcohol 24.90g; all dilutions are in perfumer's alcohol.
1. Weigh base, then heart, then top notes into a clean glass bottle.
2. Add alcohol, cap, and swirl gently until mixed; label with the date.
3. Macerate 14 days in a dark, cool cupboard, shaking gently daily; rest 2 more days.
Safety: patch-test one drop on the inner elbow for 24 hours; stop if irritated. Keep away from flames and eyes.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
