import os
from dataclasses import dataclass, field

from dotenv import load_dotenv

load_dotenv()


@dataclass
class SharedState:
    roommates: list[str]
    dietary_restrictions: list[str] = field(default_factory=list)
    week: str = "This week"
    meal_plan: list[dict] = field(default_factory=list)
    grocery_list: list[dict] = field(default_factory=list)
    chores: list[dict] = field(default_factory=list)


class Settings:
    APP_NAME = "SHAREY Assistant"
    API_KEY = os.getenv("GOOGLE_API_KEY", "")
    MODEL_NAME = os.getenv("GOOGLE_MODEL", "gemini-1.5-flash")
    ENVIRONMENT = os.getenv("APP_ENV", "development")


settings = Settings()
