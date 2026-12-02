import os
from pathlib import Path

ENTRY = """ONE-POUND BANANA CAKE
1 lb (454 g) each: flour, soft butter, sugar, eggs (~9 large, shelled), very ripe peeled bananas; plus 2 tsp baking powder, 1 tsp salt, 2 tsp vanilla.
Heat oven 325°F (165°C); grease/flour a 10-in (25-cm) tube pan.
Whisk flour, baking powder, salt. Beat butter+sugar 4-5 min till pale/fluffy; beat in eggs one by one, then vanilla. Mash bananas chunky; fold banana/flour in alternately in 3 additions, just till no dry streaks.
Level in pan, bake 75-90 min till deep-golden, springy, skewer with moist crumbs not wet batter; foil if browning fast. Cool 15 min, turn out, cool fully: tender buttery crumb, caramel crust, rich banana perfume.
Variations: 1) fold in 150 g toasted walnuts + 1 tsp cinnamon. 2) swirl 120 g melted dark chocolate through half the batter.
Tips: moist—stop at moist crumbs, overbaking dries it; even rise—room-temperature butter/eggs, gentle folding keep air in; banana flavour—black-speckled, sweet-smelling fruit, pale bananas taste flat."""

def main() -> None:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
