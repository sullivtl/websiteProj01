import json
import re


DIVIDER = "=" * 80


def parse_recipe_block(block):
    lines = block.strip().splitlines()

    name_match = re.match(r"RECIPE \d+:\s+(.+)", lines[0])
    if not name_match:
        return None
    name = name_match.group(1).strip()

    ingredients = []
    cooking_time = None
    difficulty = None
    in_ingredients = False

    for line in lines[1:]:
        stripped = line.strip()

        if stripped == "Ingredients:":
            in_ingredients = True

        elif in_ingredients and stripped.startswith("-"):
            ingredients.append(stripped.lstrip("- ").strip())

        elif stripped.startswith("Cooking Time:"):
            in_ingredients = False
            match = re.search(r"(\d+)", stripped)
            if match:
                cooking_time = int(match.group(1))

        elif stripped.startswith("Difficulty:"):
            difficulty = stripped.split(":", 1)[1].strip().lower()

    return {
        "name": name,
        "ingredients": ingredients,
        "cooking_time": cooking_time,
        "difficulty": difficulty,
    }


def parse_recipes(input_file):
    with open(input_file, "r") as f:
        content = f.read()

    sections = content.split(DIVIDER)

    recipes = []
    for section in sections:
        if not section.strip().startswith("RECIPE"):
            continue
        recipe = parse_recipe_block(section)
        if recipe:
            recipes.append(recipe)

    return recipes


def main():
    recipes = parse_recipes("recipes.txt")

    with open("recipes.json", "w") as f:
        json.dump(recipes, f, indent=2)

    print(f"Converted {len(recipes)} recipes to recipes.json")


if __name__ == "__main__":
    main()
