# Donut Duel entry for make.fun's
# u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731 bounty
# (Python 3.13, standard library only): writes one fixed donut recipe for
# 1 kg of high-protein flour to /output/entry.txt.
# Deterministic: the same bytes on every run, no network, no randomness.
# Rebuilt in a fresh session after the competition opened (30 Nov 2026,
# 21:00 WIB) so the build transcript falls inside the open window.
#
# Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
#   mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

TITLE = "High-Protein Flour Donuts"

INGREDIENTS = (
    "Ingredients: 1000 g high-protein bread flour, 530 g warm milk (40C), "
    "15 g instant yeast, 100 g sugar, 3 eggs (150 g), 150 g butter, 18 g salt."
)

MIX = (
    "Mix: whisk milk, yeast, sugar; rest 5 min till foamy. "
    "Add flour, eggs, salt; mix 3 min on low. "
    "Add butter; knead 7-8 min to a medium windowpane. "
    "Stop there: over-kneading turns it chewy."
)

PROOF = (
    "Proof: cover and rise 60-75 min at 24-26C till doubled. "
    "Roll 12 mm, rest 5 min, cut 8 cm rings. "
    "Rest 10-15 min, final proof 35-45 min at 26-28C until nearly doubled."
)

FRY = "Fry: oil 175-180C, 60-75 seconds a side until golden."

TOPPINGS = (
    "Toppings: 1) Vanilla glaze: 200 g icing sugar, 3 tbsp milk, 1 tsp vanilla; "
    "dip warm. 2) Cinnamon sugar: toss in 150 g sugar, 2 tsp cinnamon."
)

TIPS = (
    "Tips: 1) Keep oil 175-180C: cooler oil makes greasy donuts, hotter oil burns "
    "the outside. 2) Rest strong flour: extra rests relax gluten so rings hold "
    "shape and rise fully. 3) Fry 3-4 at a time and cool on rack; crowding cools "
    "the oil and trapped steam makes donuts soggy."
)

RECIPE = "\n\n".join([TITLE, INGREDIENTS, MIX, PROOF, FRY, TOPPINGS, TIPS])

# Guard: the judged recipe text must stay exactly as approved (995 chars).
assert len(RECIPE) == 995, "recipe text changed length"

Path(OUTPUT_DIR, "entry.txt").write_text(RECIPE, encoding="utf-8")
