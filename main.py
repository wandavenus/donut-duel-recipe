"""Donut Duel: Recipes Go Head to Head. Gate: 1-1000 characters. The
judge is a head baker: complete recipe with exact amounts, a step by step
method with times and temperatures, and a glaze; believable ratios and
frying temperature; clarity for a beginner; a well matched topping; and
flavour worth making rather than a gimmick.

Concepts drafted for this entry:
1. Brown-butter cardamom brioche rings with honey brown-butter glaze and
   flaky salt: enriched dough, warm spice, glossy finish.
2. Miso caramel filled donuts: striking, but filling adds a piping step
   and more ways for a beginner to fail inside 1000 characters.
3. Classic vanilla bean glazed rings: safe and clear, yet plain against a
   field of near-identical vanilla entries.
4. Lemon ricotta cake donuts, baked: no frying risk, but the judge may
   read baked rings as cake rather than donut.
5. Cinnamon sugar churro-style twists: crisp and fun, though shaping
   twists is harder to explain briefly than cutting rings.
6. Pandan coconut glazed rings: distinctive and fragrant, but pandan
   extract strength varies too much for exact amounts.

Pick: concept 1. The ratios are a proven enriched dough (500g flour,
240ml milk, 2 eggs, 80g butter, 7g yeast), proofing and frying numbers
are explicit, and brown butter plus cardamom makes it memorable without
being a stunt. Every amount, time and temperature a beginner needs fits
inside the character cap.
"""

import os

ENTRY = """Brown-Butter Cardamom Donuts (makes 12)
Dough: 500g bread flour, 60g sugar, 7g instant yeast, 5g fine salt, 2g ground cardamom, 240ml warm milk (40C), 2 eggs, 80g soft butter.
1. Whisk flour, sugar, yeast, salt and cardamom. Add milk and eggs; knead 5 minutes. Add butter a little at a time; knead 8 minutes until smooth and stretchy.
2. Cover and rise 60-75 minutes, until doubled. Roll 1.5cm thick, cut 8cm rings, rest on a floured tray 30 minutes.
3. Heat 1L neutral oil to 175C in a heavy pot. Fry 2-3 at a time, 60-75 seconds per side, until deep golden. Drain on a rack 5 minutes.
Glaze: whisk 150g icing sugar, 60g brown butter (butter cooked until nutty and amber), 30ml milk, 15g honey and a pinch of salt. Dip the warm tops, sprinkle flaky salt, let set 10 minutes. Best eaten the same day."""


def main() -> None:
    # Gate guard: the whole recipe must fit the 1000 character cap.
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
