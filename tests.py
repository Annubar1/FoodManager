from data_structs import FoodItem, Recipe, Tags
from helper import FoodManager

TEST_ITEMS = [
    ["Apple", 5, "pcs", 4, [Tags.FRUIT, Tags.HEALTHY, Tags.SWEET]],
    ["Potato", 3, "pcs", 6, [Tags.VEGETABLE, Tags.HEALTHY]],
]



def test1(food_manager: FoodManager) -> list[FoodItem]:
    list_of_items: list[FoodItem] = []
    for item in TEST_ITEMS:
        list_of_items.append(food_manager.create_food_item(item[0], item[1], item[2], item[3], item[4]))
    return list_of_items
