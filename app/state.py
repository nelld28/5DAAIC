from collections import defaultdict


class SharedState:
    def __init__(
        self,
        roommates: list[str],
        dietary_restrictions: list[str] | None = None,
        week: str = "This week",
    ) -> None:
        self.roommates = roommates or ["Alex", "Sam", "Jordan"]
        self.dietary_restrictions = dietary_restrictions or []
        self.week = week
        self.meal_plan: list[dict] = []
        self.grocery_list: list[dict] = []
        self.chores: list[dict] = []

    def add_meal_plan(self, plan: list[dict]) -> None:
        self.meal_plan = plan

    def add_grocery_list(self, grocery_list: list[dict]) -> None:
        self.grocery_list = grocery_list

    def add_chores(self, chores: list[dict]) -> None:
        self.chores = chores

    def roommate_rotation(self) -> list[str]:
        rotation = self.roommates[:]
        if len(rotation) == 1:
            return rotation
        return rotation + rotation

    def ingredient_summary(self) -> dict[str, list[str]]:
        ingredients_by_name: dict[str, list[str]] = defaultdict(list)
        for item in self.grocery_list:
            name = item.get("ingredient", "unknown")
            ingredients_by_name[name].append(item.get("quantity", "1 unit"))
        return dict(ingredients_by_name)
