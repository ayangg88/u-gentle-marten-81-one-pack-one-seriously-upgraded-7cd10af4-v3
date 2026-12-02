#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl -- Clam Vongole Bowl.

Writes the winning recipe to /output/entry.txt (1-1000 chars).
"""

import os

RECIPE = (
    "CLAM VONGOLE BOWL \u2014 1 pack chicken instant noodles. Broth boost: "
    "3 garlic cloves, sliced + 50 ml white wine + 1 tsp lemon zest + "
    "1 tsp soy sauce, stirred into the seasoning. Protein: 150 g clams. "
    "Veg: 80 g cherry tomatoes, halved; 2 spring onions, sliced. "
    "Egg: 1, poached 3 min in simmering water. Toppings: 1 tbsp lemon "
    "juice + 1 tbsp chopped parsley + 1 tsp chilli flakes. Cook: fry "
    "garlic 1 min on medium until golden. Add wine, simmer 1 min. "
    "Add 400 ml water and noodles; cook 3 min on medium-high. Add "
    "clams and tomatoes, cook 2 min covered until the clams open. "
    "Off the heat, stir in lemon juice. Top with egg, parsley and "
    "chilli flakes; discard any clam that stayed shut. Variations: "
    "swap clams for 120 g prawns, cooked 2 min; swap wine for 50 ml "
    "chicken stock plus 1 tsp vinegar. Tips: 1) Garlic golden, never "
    "brown \u2014 brown garlic turns the whole bowl bitter. 2) A clam that "
    "stayed shut is dead; throw it away. 3) Serve at once; the wine "
    "broth is light and the noodles drink it fast."
)


def main():
    assert 1 <= len(RECIPE) <= 1000, f"recipe length {len(RECIPE)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # Print with end="" so stdout is byte-identical to entry.txt
    # (no trailing newline); the entry file must be exactly 991 chars.
    print(RECIPE, end="")


if __name__ == "__main__":
    main()
