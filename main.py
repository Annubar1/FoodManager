from database_manager import Database
from helper import create_food_item, print_food_items


def main():
    db = Database()
    db.add_food_items([
        create_food_item(None, "Apple", 5.0, "pcs", 4.0, ["FRUIT", "HEALTHY", "SWEET"]),
        create_food_item(None, "Potato", 3.0, "pcs", 6.0, ["VEGETABLE", "HEALTHY"]),
        create_food_item(None, "Milk", 1.0, "liter", 1.0, ["DRINK", "DAIRY"]),
        create_food_item(None, "Coffee", 0.0, "pcs", 1.0, ["BREAKFAST", "DRINK"]),
        create_food_item(None, "Coconut", 2.0, "pcs", 0.0, ["HEALTHY", "DESSERT"]),
    ])
    #print_food_items(db.get_food_items())
    print_food_items(db.get_food_items_by_tags(["vegetable", "dairy"]))
    #print("SHOPPING LIST:")
    #print_food_items(db.generate_shopping_list())






if __name__ == "__main__":
    main()
