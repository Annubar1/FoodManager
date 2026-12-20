from data_structs import FoodItem, Recipe, Tags
from database_manager import Database
from helper import print_food_items

# insert food item, retrieve food item, delete food item, add duplicate food item, add duplicate tag,

TEST_ITEMS = [
    ["Apple", 5, "pcs", 4, ["fruit", "healthy", "sweet"]],
    ["Potato", 3, "pcs", 6, ["vegetable", "healthy"]],
    ["Milk", 1, "liter", 1, ["fluid", "dairy"]],
]


class TestSuite():
    def __init__(self) -> None:
        self.db = Database()


    def add_items(self, items = TEST_ITEMS) -> None:

        for item in items:
            self.db.add_food_item(item[0], item[1], item[2], item[3], item[4])


    def remove_item(self, id: int) -> None:
        self.db.delete_food_item(id)

    def remove_tag(self, food_id: int, tag: str) -> None:
        self.db.delete_tag(food_id, tag)

    def add_tag(self,  food_id: int, tag: str) -> None:
        self.db.add_tag_to_food_item(food_id, tag)

    def get_items(self) -> list[FoodItem]:
        return self.db.get_food_items()



def run_tests() -> None:
    testsuite = TestSuite()

    testsuite.add_items()
    print_food_items(testsuite.get_items())
    testsuite.remove_item(1)
    testsuite.remove_tag(2,"vegetable")
    testsuite.add_tag(2, "caloric")
    print_food_items(testsuite.get_items())
