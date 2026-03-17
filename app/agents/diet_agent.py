from typing import List
from app.models import DietResponse
from app.services.llm_client import LLMClient


class DietAgent:
    def __init__(self):
        self.llm = LLMClient()

    def run(self, items: List[str], diet: str, recipe_count: int) -> DietResponse:
        prompt = (f"""
            You are a dietician's assistant. Given the specified diet: {diet} and list of ingredients:
            {items}
            Return a JSON object with:
              compatible_items: an array of ingredients that comply with a {diet} diet
              suggested_recipe_ideas: EXACTLY {recipe_count} recipe ideas for a {diet} diet with the array of compatible items.
            """
        )

        response = self.llm.call_model_json(prompt, DietResponse)
        return DietResponse.model_validate(response)
