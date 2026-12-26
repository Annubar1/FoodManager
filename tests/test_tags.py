import pytest


def test_delete_tag(populated_db):
    populated_db.delete_tag(1, "fruit")

    result = populated_db.get_food_items()

    assert result[0]["tags"] == ["HEALTHY", "SWEET"]



def test_add_tag(populated_db, test_items):
    populated_db.add_tag_to_food_item(1, "round")

    food_items = populated_db.get_food_items()

    assert food_items[0]["name"] == test_items[0]["name"]
    assert food_items[0]["amount"] == test_items[0]["amount"]
    assert len(food_items[0]["tags"]) == len(test_items[0]["tags"]) + 1
