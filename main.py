import asyncio
from app.log import get_logger
import uvicorn
from fastapi import FastAPI

from app.agents.manager_agent import ManagerAgent
from app.agents.planner_agent import PlannerAgent
from app.models import AskResponse, AskInput, RecipeResponse, PlanInput, RecommendResponse

logger = get_logger("app")
app = FastAPI()

@app.get("/")
async def health() -> dict[str, str]:
    logger.info("Received / request")
    msg = {"message": "Success!"}
    logger.info("/ response: %s", msg)
    return msg


@app.post("/ask", response_model=AskResponse)
async def ask(i: AskInput) -> AskResponse:
    logger.info("Received /ask request: items=%s, diet=%s", i.items, i.diet)
    result = ManagerAgent.run(i)
    logger.info("/ask response: suggestions=%s", result.suggestions)
    return result


@app.post("/plan", response_model=RecipeResponse)
async def plan(i: PlanInput) -> RecipeResponse:
    logger.info("Received /plan request: base_recipe=%s", i.base_recipe)
    result = PlannerAgent().plan(i)
    logger.info("/plan response: title=%s", result.title)
    return result


@app.post("/recommend", response_model=RecommendResponse)
async def recommend(i: AskInput) -> RecommendResponse:
    logger.info("Received /recommend request: items=%s, diet=%s, recipe_count=%d", i.items, i.diet, i.recipe_count)
    result = PlannerAgent().recommend(i)
    logger.info("/recommend response: number of recipes=%d", len(result.recipes))
    return result


async def main():
    config = uvicorn.Config("main:app", port=8000, log_level="info")
    server = uvicorn.Server(config=config)
    await server.serve()


if __name__ == "__main__":
    asyncio.run(main())