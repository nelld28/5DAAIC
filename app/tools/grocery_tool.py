from collections import defaultdict


def build_grocery_list(meal_plan: list[dict]) -> list[dict]:
    pantry = {
        "rice": "2 bags",
        "olive oil": "1 bottle",
        "salt": "1 container",
        "pepper": "1 container",
        "garlic": "2 bulbs",
        "onions": "3",
        "bell peppers": "4",
        "spinach": "1 bag",
        "tomatoes": "4",
        "chicken": "2 lb",
        "turkey": "2 lb",
        "shrimp": "1 lb",
        "lentils": "1 bag",
        "pasta": "2 boxes",
        "quinoa": "1 bag",
        "tofu": "1 block",
        "curry paste": "1 jar",
        "tortillas": "1 pack",
    }

    grocery_map = defaultdict(list)
    for meal in meal_plan:
        meal_name = meal.get("meal", "").lower()
        for ingredient, quantity in pantry.items():
            if ingredient in meal_name:
                grocery_map[ingredient].append(quantity)

    if not grocery_map:
        grocery_map = {"eggs": ["1 dozen"], "bread": ["2 loaves"], "mixed greens": ["2 bags"]}

    return [
        {"ingredient": ingredient, "quantity": quantities[0], "needed": True}
        for ingredient, quantities in sorted(grocery_map.items())
    ]
