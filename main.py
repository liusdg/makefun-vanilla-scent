#!/usr/bin/env python3
"""Entry: Luxury Vanilla Coffee Room Scent Recipe.

Writes a short vanilla-coffee room-scent recipe from kitchen ingredients.
"""
import os

RECIPE = (
    "Vanilla-Coffee Room Scent (stovetop, no skin use, no alcohol). "
    "Ingredients: 2 tbsp ground coffee, 1 vanilla pod split (or 1 tsp vanilla extract), "
    "1 strip orange peel, 300 ml water. "
    "Steps: add all to a small pot, bring to a bare simmer, then turn off. "
    "Leave the pot on the stove for 25 minutes, replenishing water once if needed. "
    "Scent: warm roasted coffee rounded by soft vanilla and a bright citrus lift—"
    "a cozy, dessert-like aroma that settles a room. "
    "Discard solids when cool; never leave a pot simmering unattended."
)

OUTPUT_FILE = "entry.txt"


def compose_line():
    return RECIPE.strip()


def char_count():
    return len(compose_line())


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, OUTPUT_FILE), "w", encoding="utf-8") as handle:
        handle.write(compose_line())


if __name__ == "__main__":
    main()
