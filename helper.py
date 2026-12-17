from data_structs import FoodItem, Tags


def print_food_item(item: FoodItem):
    print(f"ID: {item['id']}")
    print(f"Name: {item["name"]}")
    print(f"Amount: {item['amount']}")
    print(f"Threshold: {item['threshold']}")
    print("Tags: ")
    for tag in item["tags"]:
        print(f"- {tag}")


class FoodManager():
    def __init__(self):
        self.last_id = 0

    def create_food_item(self, name: str, amount: int, unit: str, threshold: int, tags: list[Tags]) -> FoodItem:
        self.last_id += 1
        item: FoodItem = {
            "id": self.last_id,
            "name": name,
            "amount": amount,
            "unit": unit,
            "threshold": threshold,
            "tags": tags,
                }
        return item
