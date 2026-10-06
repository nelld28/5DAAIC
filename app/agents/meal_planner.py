from app.state import SharedState
from app.tools.chore_tool import assign_chores
from app.tools.grocery_tool import build_grocery_list
from app.tools.recipe_tool import suggest_recipe_for_day


def generate_meal_plan(state: SharedState, user_message: str) -> list[dict]:
    days = [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday",
    ]
    rotation = state.roommate_rotation()

    plan: list[dict] = []
    for index, day in enumerate(days):
        recipe = suggest_recipe_for_day(day, state.dietary_restrictions)
        cook = rotation[index % len(rotation)]
        plan.append(
            {
                "day": day,
                "meal": recipe,
                "cook": cook,
                "notes": f"Prepared for {state.week}.",
            }
        )

    return plan


def generate_grocery_list(meal_plan: list[dict]) -> list[dict]:
    return build_grocery_list(meal_plan)


def generate_chores(meal_plan: list[dict], roommates: list[str]) -> list[dict]:
    return assign_chores(meal_plan, roommates)
