from typing import TypedDict


class FoodItem(TypedDict):
    id: int
    name: str
    amount: int
    threshold: int
    tags: list[str]

class Recipe:
    id: int
    name: str
    ingredients: list[tuple[int, FoodItem]]
    instuction: str


def main():
    print("hello")


if __name__ == "__main__":
    main()
