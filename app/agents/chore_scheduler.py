from app.state import SharedState


def generate_chore_schedule(meal_plan: list[dict], roommates: list[str]) -> list[dict]:
    task_map = {
        "Monday": "Kitchen cleanup and prep",
        "Tuesday": "Trash and recycling",
        "Wednesday": "Dishwashing",
        "Thursday": "Bathroom reset",
        "Friday": "Sweep common areas",
        "Saturday": "Food prep and stock check",
        "Sunday": "Weekly reset and groceries",
    }

    chores: list[dict] = []
    for idx, item in enumerate(meal_plan):
        day = item.get("day", f"Day {idx + 1}")
        chores.append(
            {
                "day": day,
                "task": task_map.get(day, "Household maintenance"),
                "assignee": roommates[idx % len(roommates)],
            }
        )

    return chores
