"""Write the Fridge Raid Breakfast recipe to entry.txt.

Standard library only. The recipe text goes to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt
when the variable is unset.
"""

import os
from pathlib import Path

RECIPE = """Cheesy Spinach Eggs on Garlicky Yogurt Toast

A 10-minute, high-protein breakfast from a basic fridge, made in one pan.

Ingredients (1 serving):
- 3 large eggs
- 1/4 cup (60 g) plain Greek yogurt, divided
- 1/4 cup (28 g) shredded cheddar cheese
- 1/2 cup frozen chopped spinach
- 2 slices bread
- 1 tsp butter or oil
- 1/4 tsp garlic powder, plus salt, black pepper and chili flakes

Steps:
1. Melt the butter or oil in a skillet over medium heat. Toast the bread 1-2 min per side until crisp, then plate it.
2. Tip in the frozen spinach with a pinch of salt and cook 2 min until thawed and dry.
3. Whisk the eggs with 2 tbsp yogurt, salt and pepper. Pour into the skillet over medium-low heat.
4. Fold gently for 2 min until soft curds form, then fold in the cheddar until melted.
5. Stir the garlic powder into the remaining yogurt, spread it on the toast, top with the eggs and chili flakes.

Estimated protein: ~38 g per serving"""


def main() -> None:
    text = RECIPE
    encoded = text.encode("utf-8")  # raises if the text is not valid UTF-8
    assert 1 <= len(text) <= 1000, (
        f"recipe is {len(text)} characters, must be 1-1000"
    )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(encoded)
    assert output_path.read_bytes() == encoded, "round-trip mismatch"
    print(f"wrote {output_path}")
    print(f"characters: {len(text)}")
    print(f"bytes: {len(encoded)}")


if __name__ == "__main__":
    main()
