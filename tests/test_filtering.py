import pytest


@pytest.mark.parametrize(
    "search_term, expected_count",
    [
        ("mi", 1),
        ("ap", 1),
        ("co", 2),
        ("xyz", 0),
    ]
)
def test_name_filtering(populated_db, search_term, expected_count, test_items):
    result = populated_db.get_food_items(name=search_term)
    result2 = populated_db.get_food_items(name="")

    assert len(result) == expected_count
    assert len(result2) == len(test_items)


def test_tag_filtering(populated_db):
    result = populated_db.get_food_items_filtered_for_tags(["vegetable", "dairy"])

    assert len(result) == 2
