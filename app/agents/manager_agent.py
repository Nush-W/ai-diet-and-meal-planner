from app.agents.diet_agent import DietAgent
from app.agents.inventory_agent import InventoryAgent
from app.models import AskResponse, AskInput


class ManagerAgent:
    @staticmethod
    def run(i: AskInput) -> AskResponse:
        inventory_response = InventoryAgent().run(i.items)
        diet_response = DietAgent().run(inventory_response.usable_items, i.diet, i.recipe_count)
        ask_response = AskResponse(
            usable_items=inventory_response.usable_items,
            diet_filtered=diet_response.compatible_items,
            suggestions=diet_response.suggested_recipe_ideas
        )
        return AskResponse.model_validate(ask_response)
