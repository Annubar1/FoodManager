from data_structs import FoodItem, Tags


def print_food_items(items: list[FoodItem]):
    for item in items:
        print(f"ID: {item['id']}")
        print(f"Name: {item["name"]}")
        print(f"Amount: {item['amount']}")
        print(f"Threshold: {item['threshold']}")
        print("Tags: ")
        for tag in item["tags"]:
            print(f"- {tag}")


def create_food_item(id: int, name: str, amount: int, unit: str, threshold: int, tags: list[Tags]) -> FoodItem:
    item: FoodItem = {
        "id": id,
        "name": name,
        "amount": amount,
        "unit": unit,
        "threshold": threshold,
        "tags": tags,
            }
    return item
