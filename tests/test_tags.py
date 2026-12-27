import pytest


def test_add_tag(populated_db, test_items):
    populated_db.add_tag_to_food_item(1, "round")

    food_items = populated_db.get_food_items()

    assert food_items[0]["name"] == test_items[0]["name"]
    assert food_items[0]["amount"] == test_items[0]["amount"]
    assert food_items[0]["tags"] == test_items[0]["tags"] + ["ROUND"]


def test_add_duplicate_tag(populated_db, test_items):
    food_id = populated_db.get_food_items()[0]["id"]
    tags = populated_db.get_food_items(ids = [food_id])[0]["tags"]
    populated_db.add_tag_to_food_item(food_id, tags[0])

    assert populated_db.get_food_items(ids = [food_id])[0]["tags"] == tags
    assert len(populated_db.get_food_items()) == len(test_items)

def test_get_non_existent_tag(populated_db):
    food_id = populated_db.get_food_items_by_tags("non_existent_tag")

    assert food_id is None or food_id == []


def test_delete_tag(populated_db, test_items):
    populated_db.delete_tag(1, "fruit")
    result = populated_db.get_food_items()
    assert_list = test_items[0]["tags"].copy()
    assert_list.remove("FRUIT")

    assert result[0]["tags"] == assert_list


def test_delete_non_existent_tag(populated_db, test_items):
    food_item = populated_db.get_food_items()[0]
    populated_db.delete_tag(food_item["id"], "non_existent_tag")

    assert populated_db.get_food_items(ids = [food_item["id"]])[0]["tags"] == test_items[0]["tags"]


@pytest.mark.parametrize(
    "index, tag",
    [
        (0, "TEST"),
        (1, "TEST"),
        (2, "TEST"),
        (3, "TEST"),
    ]
)
def test_same_tag_on_multiple_food_items(populated_db, index, tag, test_items):
    food_items = populated_db.get_food_items()
    populated_db.add_tag_to_food_item(food_items[index]["id"], tag)
    food_items = populated_db.get_food_items()

    assert sorted(food_items[index]["tags"]) == sorted(test_items[index]["tags"] + [tag])


def test_get_food_item_by_tags(populated_db, test_items):
    filter_tags = ["HEALTHY", "DRINK", "non_existent_tag"]
    food_items = populated_db.get_food_items_by_tags(filter_tags)

    assert sorted([item["name"] for item in food_items]) == sorted([item["name"] for item in test_items if any(tag in item["tags"] for tag in filter_tags)])
