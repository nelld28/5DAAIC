# SHAREY Assistant

A starter multi-agent assistant for the SHAREY project.

## What is included

- FastAPI chat endpoint at `/chat`
- Shared state model for housemates, dietary restrictions, and weekly planning
- Agent-style workflow for:
  - meal planning
  - grocery list generation
  - chore scheduling
- Docker support for local deployment

## Project structure

```text
app/
  __init__.py
  main.py
  config.py
  state.py
  models.py
  agents/
    meal_planner.py
    grocery_manager.py
    chore_scheduler.py
  tools/
    recipe_tool.py
    grocery_tool.py
    chore_tool.py
```

## Quick start

1. Create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Start the app:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

4. Test the endpoint:

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "roommates": ["Alex", "Sam", "Jordan"],
    "dietary_restrictions": ["vegetarian"],
    "week": "Week 1",
    "message": "Create a weekly meal and chore plan."
  }'
```

## Future upgrade

This scaffold is intentionally simple and local-first. The next step is to connect it to Google Gemini / ADK for real LLM reasoning and tool-calling while keeping the same structure.
