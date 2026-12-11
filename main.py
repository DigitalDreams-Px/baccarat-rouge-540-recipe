#!/usr/bin/env python3
"""Baccarat Rouge 540 — home recipe (inspired-by blend).

Writes the DIY recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.
Stdlib only.
"""
import os

ENTRY = """Baccarat Rouge 540 — Home Recipe (inspired-by blend)

CONCENTRATE (10 ml, amber bottle):
- Saffron: 3 drops saffron absolute
- Jasmine: 4 drops jasmine absolute
- Amberwood: 6 drops amberwood oil
- Ambergris: 2 drops ambroxan
- Fir balsam: 3 drops fir balsam absolute
- Cedar: 4 drops cedarwood oil
- Sugar cane: 2 drops sugar-cane accord
- Oakmoss: 1 drop oakmoss absolute

METHOD: Add base notes first (balsam, cedar, oakmoss, ambroxan), then heart (amberwood), then top (saffron, jasmine). Swirl after each. Top up to 10 ml with perfumer's alcohol.

DILUTE: Mix 2 ml concentrate with 8 ml perfumer's alcohol for a 20% eau de parfum.

MACERATE: Seal and keep in a cool, dark place for 4 weeks, shaking weekly. Harsh before week 2; the saffron-amberwood spine softens as the balsam rounds out.

WEAR & STORE: 2-3 sprays on wrists and neck; lasts 8+ hours. Store upright, away from heat and light; use within 12 months. Patch-test first — oakmoss and jasmine can irritate skin.
"""

# Note: the 1-drop oakmoss cap matters — it is a powerful fixative and
# sensitiser, so more would dominate the blend and risk irritation.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
