from typing import List, Optional

from pydantic import BaseModel, Field


class HouseholdRequest(BaseModel):
    roommates: List[str] = Field(..., description="List of housemates")
    dietary_restrictions: List[str] = Field(default_factory=list)
    week: str = "This week"
    message: str = "Plan meals, groceries, and chores for the week."


class MealPlanItem(BaseModel):
    day: str
    meal: str
    cook: str
    notes: Optional[str] = None


class GroceryItem(BaseModel):
    ingredient: str
    quantity: str
    needed: bool = True


class ChoreAssignment(BaseModel):
    day: str
    task: str
    assignee: str


class ChatResponse(BaseModel):
    summary: str
    meal_plan: List[MealPlanItem]
    grocery_list: List[GroceryItem]
    chores: List[ChoreAssignment]
