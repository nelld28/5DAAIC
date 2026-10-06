from app.state import SharedState
from app.tools.grocery_tool import build_grocery_list
from app.tools.chore_tool import assign_chores


def generate_grocery_list(meal_plan: list[dict]) -> list[dict]:
    return build_grocery_list(meal_plan)


def generate_chores(meal_plan: list[dict], roommates: list[str]) -> list[dict]:
    return assign_chores(meal_plan, roommates)
