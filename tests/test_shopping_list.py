import pytest
from data_structs import FoodItem


def test_shopping_list(populated_db):
    shopping_list: list[FoodItem] = populated_db.generate_shopping_list()

    assert len(shopping_list) == 2
