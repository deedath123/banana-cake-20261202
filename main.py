#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake - make.fun bounty entry.

Writes the recipe text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The text is a complete classic banana cake recipe: one pound each of flour,
butter, sugar, eggs and very ripe bananas, every amount in pounds and grams,
mixing and baking steps with times and temperatures, two variation ideas and
three fail-proof tips. Pure ASCII, 998 characters - inside the 1000 cap.
"""

import os

ENTRY = """One Pound, One Perfect Banana Cake

1 lb (454 g) each: plain flour, soft butter, caster sugar, eggs (about 9 large), very ripe bananas (4-5 black-skinned). Plus 2 tsp baking powder, 1 tsp soda, 1/2 tsp salt, 2 tsp vanilla.

Heat oven to 350F (175C). Butter two 9x5-in tins, line with parchment. Mash bananas to a pulp. Cream butter and sugar 4 min till pale. Beat in eggs one at a time, then vanilla and banana. Fold in flour, baking powder, soda and salt until just combined.

Split in tins. Bake 60-70 min until deep gold and cracked, a skewer in the centre clean. Cool 15 min in the tin, then on a rack. Slice thick: moist tender crumb, warm banana, brown-butter aroma.

Variations: fold in 100 g dark choc chips + 1 tsp cinnamon; or brown half the butter, drizzle cooled cake with salted caramel.

Tips: (1) Bananas must be nearly black - pale ones bake bland. (2) Stop once flour disappears, or the crumb turns tough. (3) Top browning early? Tent with foil - the centre still needs full time.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    assert 1 <= len(text.rstrip("\n")) <= 1000, len(text)
    assert all(ord(c) < 128 for c in text), "entry must be pure ASCII"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"wrote {path}: {len(text.rstrip(chr(10)))} chars")


if __name__ == "__main__":
    main()
