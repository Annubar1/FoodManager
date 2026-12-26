import pytest
from data_structs import FoodItem
from database_manager import Database
from helper import create_food_item


#just run "uv run python -m pytest" in the cl


@pytest.fixture
def test_items() -> list[FoodItem]:
    return [
        create_food_item(None, "Apple", 5, "pcs", 4, ["fruit", "healthy", "sweet"]),
        create_food_item(None, "Potato", 3, "pcs", 6, ["vegetable", "healthy"]),
        create_food_item(None, "Milk", 1, "liter", 1, ["fluid", "dairy"]),
        create_food_item(None, "Coffee", 0, "pcs", 1, ["breakfast", "drink"]),
        create_food_item(None, "Coconut", 2, "pcs", 0, ["healthy", "dessert"]),
    ]


@pytest.fixture
def db(tmp_path):
    database_path = tmp_path / "test.db"
    database = Database(str(database_path))

    return database


@pytest.fixture
def populated_db(db, test_items):
    db.add_food_items(test_items)
    return db
