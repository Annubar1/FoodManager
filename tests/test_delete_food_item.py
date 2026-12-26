import pytest


def test_delete_food_item(populated_db, test_items):
    populated_db.delete_food_item(1)

    assert len(populated_db.get_food_items()) == len(test_items) - 1
