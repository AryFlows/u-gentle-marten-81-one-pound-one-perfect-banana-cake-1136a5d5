import os
from pathlib import Path

ENTRY = """Classic Five-Pound Banana Cake
Need 1 lb (454g) each: flour, soft butter, sugar, eggs (about 8 large, room temp), very ripe peeled bananas; +2 tsp baking powder, 1 tsp each soda/salt, 2 tsp vanilla.
1 Heat 170°C/325°F; line two 23×13cm (9×5in) loaf pans.
2 Beat butter+sugar 4–5 min to pale/fluffy.
3 Beat eggs in one by one, 30 sec each+vanilla.
4 Mix flour+baking powder+soda+salt; fold in 3 lots, no streaks.
5 Fork-mash bananas; fold in, split, level.
6 Bake 55–65 min: golden, springs back, pulls from sides, skewer=moist crumbs not wet.
7 Cool 15 min in pans, 1 hr on rack, slice. Golden crust, tender moist crumb, banana-caramel aroma.
Variations: 1) Walnut: brown butter, 227g brown sugar, +100g walnuts. 2) Chocolate: swap 50g flour for cocoa, +150g choc chips.
Tips: 1) Moist crumb: weigh peeled bananas; moist crumbs=done—overbaking dries. 2) Even rise: room-temp butter/eggs emulsify; oven shut 40 min. 3) Banana flavour: black-speckled bananas+chunky mash; ripe sugars are deepest."""

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
