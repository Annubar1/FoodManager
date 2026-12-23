from database_manager import Database
from helper import create_food_item, print_food_items
from tests.test_database import TEST_ITEMS

def main():
    db = Database()
    db.add_food_items(TEST_ITEMS)
    #print_food_items(db.get_food_items())
    print_food_items(db.get_food_items_filtered_for_tags(["vegetable", "dairy"]))
    #print("SHOPPING LIST:")
    #print_food_items(db.generate_shopping_list())






if __name__ == "__main__":
    main()
