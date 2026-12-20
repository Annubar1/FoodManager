import pytest
from database_manager import Database

#just run "uv run python -m pytest" in the cl

@pytest.fixture
def db(tmp_path):
    database_path = tmp_path / "test.db"
    database = Database(str(database_path))

    return database


def test_add_food_item(db):
    db.add_food_item(
        name="Apple",
        amount=5,
        unit="pcs",
        threshold=2,
        tags=["fruit", "healthy", "sweet"]
    )

    food_items = db.get_food_items()

    assert len(food_items) == 1
    assert food_items[0]["name"] == "Apple"
    assert food_items[0]["amount"] == 5
    assert len(food_items[0]["tags"]) == 3
