from collections import defaultdict


def assign_chores(meal_plan: list[dict], roommates: list[str]) -> list[dict]:
    tasks = {
        "Monday": "Kitchen cleanup and prep",
        "Tuesday": "Trash and recycling",
        "Wednesday": "Dishwashing",
        "Thursday": "Bathroom reset",
        "Friday": "Sweep common areas",
        "Saturday": "Food prep and stock check",
        "Sunday": "Weekly reset and groceries",
    }

    chores: list[dict] = []
    for idx, meal in enumerate(meal_plan):
        day = meal.get("day", f"Day {idx + 1}")
        assignee = roommates[idx % len(roommates)]
        chores.append(
            {
                "day": day,
                "task": tasks.get(day, "Household maintenance"),
                "assignee": assignee,
            }
        )

    return chores
