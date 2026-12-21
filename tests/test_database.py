import pytest
from database_manager import Database

#just run "uv run python -m pytest" in the cl

TEST_ITEMS = [
    ["Apple", 5, "pcs", 4, ["fruit", "healthy", "sweet"]],
    ["Potato", 3, "pcs", 6, ["vegetable", "healthy"]],
    ["Milk", 1, "liter", 1, ["fluid", "dairy"]],
]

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


def test_delete_food_item(db):
    db.add_food_item(
        name="Apple",
        amount=5,
        unit="pcs",
        threshold=2,
        tags=["fruit", "healthy", "sweet"]
    )

    db.delete_food_item(1)

    food_items = db.get_food_items()

    assert len(food_items) == 0


def test_delete_tag(db):
    db.add_food_item(
        name="Apple",
        amount=5,
        unit="pcs",
        threshold=2,
        tags=["fruit", "healthy", "sweet"]
    )

    db.delete_tag(1, "fruit")

    food_items = db.get_food_items()

    assert len(food_items) == 1
    assert food_items[0]["name"] == "Apple"
    assert food_items[0]["amount"] == 5
    assert len(food_items[0]["tags"]) == 2


def test_duplicate_food_item(db):
    db.add_food_item(
        name="Apple",
        amount=5,
        unit="pcs",
        threshold=2,
        tags=["fruit", "healthy", "sweet"]
    )
    db.add_food_item(
        name="Apple",
        amount=4,
        unit="l",
        threshold=3,
        tags=["vegetable", "unhealthy"]
    )

    food_items = db.get_food_items()

    assert len(food_items) == 1
    assert food_items[0]["name"] == "Apple"
    assert food_items[0]["amount"] == 5
    assert len(food_items[0]["tags"]) == 3


def test_add_tag(db):
    db.add_food_item(
        name="Apple",
        amount=5,
        unit="pcs",
        threshold=2,
        tags=["fruit", "healthy", "sweet"]
    )

    db.add_tag_to_food_item(1, "round")

    food_items = db.get_food_items()

    assert len(food_items) == 1
    assert food_items[0]["name"] == "Apple"
    assert food_items[0]["amount"] == 5
    assert len(food_items[0]["tags"]) == 4
