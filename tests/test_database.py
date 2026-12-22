import pytest
from data_structs import FoodItem
from database_manager import Database
from helper import create_food_item, print_food_items

#just run "uv run python -m pytest" in the cl

TEST_ITEMS: list[FoodItem] = [
    create_food_item(None, "Apple", 5, "pcs", 4, ["fruit", "healthy", "sweet"]),
    create_food_item(None, "Potato", 3, "pcs", 6, ["vegetable", "healthy"]),
    create_food_item(None, "Milk", 1, "liter", 1, ["fluid", "dairy"]),
    create_food_item(None, "Coffee", 0, "pcs", 1, ["breakfast", "drink"]),
]


@pytest.fixture
def db(tmp_path):
    database_path = tmp_path / "test.db"
    database = Database(str(database_path))

    return database


def test_add_food_item(db):
    db.add_food_items(
        [TEST_ITEMS[0]]
    )

    food_items = db.get_food_items()

    assert len(food_items) == 1
    assert food_items[0]["name"] == TEST_ITEMS[0]["name"]
    assert food_items[0]["amount"] == TEST_ITEMS[0]["amount"]
    assert len(food_items[0]["tags"]) == len(TEST_ITEMS[0]["tags"])


def test_delete_food_item(db):
    db.add_food_items(
        [TEST_ITEMS[0]]
    )

    db.delete_food_item(1)

    food_items = db.get_food_items()

    assert len(food_items) == 0


def test_delete_tag(db):
    db.add_food_items(
        [TEST_ITEMS[0]]
    )

    food_items = db.get_food_items()

    db.delete_tag(food_items[0]["id"], food_items[0]["tags"][0])

    food_items = db.get_food_items()

    assert len(food_items) == 1
    assert food_items[0]["name"] == TEST_ITEMS[0]["name"]
    assert food_items[0]["amount"] == TEST_ITEMS[0]["amount"]
    assert len(food_items[0]["tags"]) == len(TEST_ITEMS[0]["tags"]) - 1


def test_duplicate_food_item(db):
    db.add_food_items([TEST_ITEMS[0]])
    db.add_food_items([TEST_ITEMS[0]])

    food_items = db.get_food_items()

    assert len(food_items) == 1
    assert food_items[0]["name"] == TEST_ITEMS[0]["name"]
    assert food_items[0]["amount"] == TEST_ITEMS[0]["amount"]
    assert len(food_items[0]["tags"]) == len(TEST_ITEMS[0]["tags"])


def test_add_tag(db):
    db.add_food_items([TEST_ITEMS[0]])

    db.add_tag_to_food_item(1, "round")

    food_items = db.get_food_items()

    assert len(food_items) == 1
    assert food_items[0]["name"] == TEST_ITEMS[0]["name"]
    assert food_items[0]["amount"] == TEST_ITEMS[0]["amount"]
    assert len(food_items[0]["tags"]) == len(TEST_ITEMS[0]["tags"]) + 1


def create_shopping_list(db):
    db.add_food_items(TEST_ITEMS)

    shopping_list: list[tuple[int,int]] = db.generate_shopping_list()

    food_items: list[FoodItem] = db.get_food_items([item[0] for item in shopping_list])

    shopping_items: list[tuple[FoodItem, int]] = []

    for i, item in enumerate(food_items):
        shopping_items.append((item, shopping_list[i][1]))

    print(shopping_list)
    print(shopping_items)

    assert len(shopping_items) == 2
