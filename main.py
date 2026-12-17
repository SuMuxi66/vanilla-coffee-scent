import os

ENTRY = """Velvet Espresso - room scent only
You need: 500 ml water, 3 tbsp whole coffee beans, 1 split vanilla pod (or 2 tsp extract), 1 tbsp dark brown sugar, 1 cinnamon stick, 3 cardamom pods, a strip of orange peel, a pinch of salt.
1. Crack the beans once with a pan base - broken, not ground.
2. Everything into a small pot; bring just to a simmer, never a boil.
3. Lowest heat, lid ajar, 45-60 minutes; if the level falls by a third, add hot water, never cold.
4. Stir in 1 tsp cocoa at the end, rest 10 minutes, and stand the pot near (not on) a radiator or doorway draft.
Scent: cashmere and espresso - roasted beans up front, vanilla melting through the middle, orange and cardamom keeping it from turning sweet. Refresh next day with 250 ml water; discard after two uses."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
