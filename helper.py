from data_structs import FoodItem


def print_food_items(items: list[FoodItem]):
    for item in items:
        print(f"ID: {item['id']}")
        print(f"Name: {item["name"]}")
        print(f"Amount: {item['amount']}")
        print(f"Threshold: {item['threshold']}")
        if "demand" in item:
            print(f"Demand: {-item['demand']}")
        print("Tags: ")
        for tag in item["tags"]:
            print(f"- {tag}")


def create_food_item(id: int|None, name: str, amount: float, unit: str, threshold: float, tags: list[str], demand: float | None = None) -> FoodItem:
    item: FoodItem = {
        "id": id,
        "name": name,
        "amount": amount,
        "unit": unit,
        "threshold": threshold,
        "tags": tags,
            }

    if demand is not None:
        item["demand"] = demand

    return item


def make_food_item_list(items: list[FoodItem]) -> list[FoodItem]:

    food_items = []

    for item in items:
        food_items.append(
            create_food_item(
                item["id"],
                item["name"],
                item["amount"],
                item["unit"],
                item["threshold"],
                item["tags"]
        ))
    return food_items
