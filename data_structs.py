from enum import StrEnum
from typing import TypedDict


class Tags(StrEnum):
    FRUIT = "fruit"
    VEGETABLE = "vegetable"
    SWEET = "sweet"
    SALTY = "salty"
    HEALTHY = "healthy"
    UNHEALTHY = "unhealthy"

class FoodItem(TypedDict):
    id: int|None
    name: str
    amount: int
    unit: str
    threshold: int
    tags: list[str]

class Recipe(TypedDict):
    id: int
    name: str
    ingredients: list[tuple[int, FoodItem]]
    instuction: str
