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
