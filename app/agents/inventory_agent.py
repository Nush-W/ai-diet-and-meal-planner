from app.models import InventoryResponse
from app.services.llm_client import LLMClient
from typing import List


class InventoryAgent:
    def __init__(self):
        self.llm = LLMClient()

    def run(self, items: List[str]) -> InventoryResponse:
        prompt = (f"""
            You are a kitchen assistant. Given the JSON array of ingredients:
            {items}
            Return a JSON object with:
              usable_items: an array of ingredients that are non-empty and suitable for cooking (remove blank or invalid entries),
              message: a short confirmation string.
            """
        )

        response = self.llm.call_model_json(prompt, InventoryResponse)
        return InventoryResponse.model_validate(response)
