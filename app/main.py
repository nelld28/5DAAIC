from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app.agents.chore_scheduler import generate_chore_schedule
from app.agents.grocery_manager import generate_grocery_list
from app.agents.meal_planner import generate_meal_plan
from app.models import ChatResponse, HouseholdRequest
from app.state import SharedState

app = FastAPI(title="SHAREY Assistant")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "SHAREY Assistant"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: HouseholdRequest) -> ChatResponse:
    state = SharedState(
        roommates=request.roommates,
        dietary_restrictions=request.dietary_restrictions,
        week=request.week,
    )

    meal_plan = generate_meal_plan(state, request.message)
    grocery_list = generate_grocery_list(meal_plan)
    chores = generate_chore_schedule(meal_plan, state.roommates)

    state.add_meal_plan(meal_plan)
    state.add_grocery_list(grocery_list)
    state.add_chores(chores)

    return ChatResponse(
        summary=f"Created a household plan for {', '.join(state.roommates)} for {state.week}.",
        meal_plan=[
            {
                "day": item["day"],
                "meal": item["meal"],
                "cook": item["cook"],
                "notes": item.get("notes"),
            }
            for item in meal_plan
        ],
        grocery_list=[
            {
                "ingredient": item["ingredient"],
                "quantity": item["quantity"],
                "needed": item.get("needed", True),
            }
            for item in grocery_list
        ],
        chores=[
            {"day": item["day"], "task": item["task"], "assignee": item["assignee"]}
            for item in chores
        ],
    )


@app.exception_handler(Exception)
async def generic_exception_handler(_request, exc: Exception):
    return JSONResponse(status_code=500, content={"detail": str(exc)})


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
