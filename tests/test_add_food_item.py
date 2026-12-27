import pytest
from helper import create_food_item


def test_add_food_item(populated_db):

    result = populated_db.get_food_items()

    assert result[0] == {
        "id": 1,
        "name": "Apple",
        "amount": 5,
        "unit": "pcs",
        "threshold": 4,
        "tags": ["FRUIT", "HEALTHY", "SWEET"] #this could break if the order of tags is not exactly this
    }


def test_duplicate_food_item(populated_db, test_items):
    duplicate_item = test_items[1].copy()
    duplicate_item["unit"] = "FALSE UNIT"
    duplicate_item["threshold"] = 99

    populated_db.add_food_items([duplicate_item])

    result = populated_db.get_food_items(name=duplicate_item["name"])

    assert len(populated_db.get_food_items()) == len(test_items)
    assert result[0]["unit"] == test_items[1]["unit"]
    assert result[0]["threshold"] == test_items[1]["threshold"]


def test_add_food_item_without_tags(populated_db):
    food_item = create_food_item(name="test", amount=3, unit="liter", threshold=4)
    populated_db.add_food_items([food_item])

    assert populated_db.get_food_items(name="test")[0]["name"] == food_item["name"]
    assert populated_db.get_food_items(name="test")[0]["amount"] == food_item["amount"]
    assert populated_db.get_food_items(name="test")[0]["unit"] == food_item["unit"]
    assert populated_db.get_food_items(name="test")[0]["threshold"] == food_item["threshold"]
    assert populated_db.get_food_items(name="test")[0]["tags"] == food_item["tags"]
