from typing import List

from app.agents.manager_agent import ManagerAgent
from app.models import RecipeResponse, PlanInput, AskInput, RecommendResponse
from app.services.llm_client import LLMClient


class PlannerAgent:
    def __init__(self):
        self.llm = LLMClient()

    def plan(self, i: PlanInput) -> RecipeResponse:
        prompt = f"You are a kitchen assistant. Given the recipe idea: {i.base_recipe} you return a detailed cooking plan."

        response = self.llm.call_model_json(prompt, RecipeResponse)
        return RecipeResponse.model_validate(response)

    def recommend(self, i: AskInput) -> RecommendResponse:
        ask_response = ManagerAgent.run(i)
        recommended_recipes: List[RecipeResponse] = []
        for recipe in ask_response.suggestions:
            response = self.plan(PlanInput(base_recipe=recipe))
            recommended_recipes.append(RecipeResponse.model_validate(response))
        return RecommendResponse(recipes=recommended_recipes)
