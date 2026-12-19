"""Midnight Pantry Rescue entry: one recipe card, stdlib only."""

import os

CARD = """Smoky Chickpea, Tomato & Egg Skillet
Serves 1 - 12 min - one pan
You need: 1 tbsp olive oil; 1/2 tsp each smoked paprika + cumin; pinch chilli flakes; 1 small garlic clove, sliced (or 1/4 tsp garlic powder); 200g tinned tomatoes; 200g tinned chickpeas, drained; 1/2 tsp each sugar + fine salt; 2 eggs; 1 tsp lemon juice or vinegar; black pepper; 1 thick slice bread.
1. Medium heat: oil + spices 30 sec, until fragrant, not smoking. Garlic 30 sec more.
2. Add tomatoes, chickpeas, sugar, salt. Simmer 5 min, mashing 1/4 of the chickpeas so the sauce thickens.
3. Make 2 wells, crack in eggs, lid on, low heat 4-5 min: whites set, yolks runny.
4. Toast bread while eggs cook. Lemon + pepper over top; eat from the pan, bread for scooping.
Pro tip: Never lift the lid on the eggs. Trapped steam sets the whites evenly; peeking drops the heat, so yolks overcook before whites firm.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(CARD)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
