DEFAULT_RECIPES = {
    "Monday": "Vegetable stir-fry with rice",
    "Tuesday": "Chicken fajita bowls",
    "Wednesday": "Lentil pasta salad",
    "Thursday": "Turkey chili",
    "Friday": "Shrimp tacos",
    "Saturday": "Vegetarian curry",
    "Sunday": "Sheet-pan chicken and vegetables",
}


def get_recipe_catalog() -> dict[str, str]:
    return DEFAULT_RECIPES.copy()


def suggest_recipe_for_day(day: str, dietary_restrictions: list[str]) -> str:
    recipe = get_recipe_catalog().get(day, "Balanced home-cooked dinner")

    if "vegetarian" in [item.lower() for item in dietary_restrictions]:
        if "chicken" in recipe.lower() or "turkey" in recipe.lower() or "shrimp" in recipe.lower():
            return "Vegetable quinoa bowls"

    if "vegan" in [item.lower() for item in dietary_restrictions]:
        return "Tofu and vegetable stir-fry"

    return recipe
