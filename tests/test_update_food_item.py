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
        ),
        (
            {"id": 999999,
            "name": "Pear",
            "amount": 12.0,
            "unit": "liter",
            "threshold": 8.0},
            []
        ),
    ]
)
def test_update_item(populated_db, updates, expected_item, test_items):
    populated_db.update_food_item(food_id=updates["id"], name=updates.get("name"), amount=updates.get("amount"), unit=updates.get("unit"), threshold=updates.get("threshold"))

    food_list = populated_db.get_food_items(ids = [updates["id"]])
    result = food_list[0] if 0 < len(food_list) else []
    if result != []:
        tags = result.pop("tags", None)
    else:
        tags = []

    assert result == expected_item
    assert sorted(tags) == sorted(test_items[updates["id"] - 1]["tags"] if updates["id"] - 1 < len(test_items) else [])


def test_update_item_without_any_change(populated_db, test_items):
    populated_db.update_food_item(food_id=2)
    result = populated_db.get_food_items(ids=[2])[0]

    assert result["name"] == test_items[1]["name"]
    assert result["amount"] == test_items[1]["amount"]
    assert result["unit"] == test_items[1]["unit"]
    assert result["threshold"] == test_items[1]["threshold"]
    assert sorted(result["tags"]) == sorted(test_items[1]["tags"])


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
