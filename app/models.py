from pydantic import BaseModel
from typing import List


class AskInput(BaseModel):
    items: List[str]
    diet: str
    recipe_count: int = 5


class AskResponse(BaseModel):
    usable_items: List[str]
    diet_filtered: List[str]
    suggestions: List[str]


class InventoryResponse(BaseModel):
    usable_items: List[str]
    message: str


class DietResponse(BaseModel):
    compatible_items: List[str]
    suggested_recipe_ideas: List[str]


class RecipeStep(BaseModel):
    step_number: int
    instruction: str


class PlanInput(BaseModel):
    base_recipe: str


class RecipeResponse(BaseModel):
    title: str
    ingredients: List[str]
    steps: List[RecipeStep]


class RecommendResponse(BaseModel):
    recipes: List[RecipeResponse]

