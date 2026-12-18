from data_structs import FoodItem, Recipe, Tags
from database_manager import Database

# insert food item, retrieve food item, delete food item, add duplicate food item, add duplicate tag,

TEST_ITEMS = [
    ["Apple", 5, "pcs", 4, ["fruit", "healthy", "sweet"]],
    ["Potato", 3, "pcs", 6, ["vegetable", "healthy"]],
    ["Milk", 1, "liter", 1, ["fluid", "dairy"]],
]


class TestSuite():
    def __init__(self) -> None:
        self.db = Database()


    def add_items(self) -> None:

        for item in TEST_ITEMS:
            self.db.add_food_item(item[0], item[1], item[2], item[3], item[4])


    def remove_item(self) -> None:
        pass

    def remove_tag(self) -> None:
        pass

    def add_tag(self) -> None:
        pass

    def get_items(self) -> list[FoodItem]:
        return self.db.get_food_items()


def run_tests() -> list[FoodItem]:
    testsuite = TestSuite()

    testsuite.add_items()
    return testsuite.get_items()
