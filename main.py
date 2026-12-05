from pathlib import Path

RECIPE = """Cheesy Spinach Eggs on Garlicky Yogurt Toast

Ingredients (1 serving):
- 3 large eggs
- 1/4 cup (60g) plain Greek yogurt, divided
- 1/4 cup (28g) shredded cheddar cheese
- 1/2 cup frozen chopped spinach
- 2 slices bread
- 1 tsp butter or oil
- 1/4 tsp garlic powder, salt, black pepper, chili flakes

Steps:
1. Heat 1 tsp butter or oil in a skillet over medium heat. Toast 2 slices of bread 1-2 min per side until crisp, then plate.
2. Add frozen spinach and a pinch of salt to the skillet; cook 2 min until thawed and dry.
3. Whisk 3 eggs, 2 tbsp yogurt, salt, and pepper in a mug. Pour into the skillet over medium-low heat.
4. Gently fold eggs 2 min until soft curds form; fold in cheddar until melted.
5. Mix remaining 2 tbsp yogurt with garlic powder and spread on toast. Top with eggs and chili flakes.

Estimated Protein: ~38g per serving"""

output_path = Path("/output/entry.txt")
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(RECIPE, encoding="utf-8")
