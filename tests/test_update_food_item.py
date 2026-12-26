import pytest


@pytest.mark.parametrize(
    "updates, expected_item",
    [
        (
            {"id": 1,
            "name": "Pear",
            "amount": 12.0,
            "unit": "liter",
            "threshold": 8.0},
            {"id": 1,
            "name": "Pear",
            "amount": 12.0,
            "unit": "liter",
            "threshold": 8.0}
        )
    ]
)
def test_update_item(populated_db, updates, expected_item, test_items):
    populated_db.update_food_item(food_id=updates["id"], name=updates["name"], amount=updates["amount"], unit=updates["unit"], threshold=updates["threshold"])
    expected_item["tags"] = [item.upper() for item in test_items[0]["tags"]]

    result = populated_db.get_food_items(ids = [updates["id"]])

    assert result == [expected_item]


@pytest.mark.parametrize(
    "updates, expected_item",
    [
        (
            {"id": 1,
            "name": "Pear",
            "amount": 12,
            "unit": "liter",
            "threshold": 8},
            {"id": 1,
            "name": "Pear",
            "amount": 12,
            "unit": "liter",
            "threshold": 8}
        )
    ]
)
def test_update_item_partial(populated_db, updates, expected_item, test_items):
    populated_db.update_food_item(food_id=updates["id"], name=updates["name"], amount=updates["amount"])

    result = populated_db.get_food_items(ids = [updates["id"]])[0]

    assert result["name"] == expected_item["name"]
    assert result["amount"] == expected_item["amount"]
    assert result["unit"] == test_items[0]["unit"]
    assert result["threshold"] == test_items[0]["threshold"]
