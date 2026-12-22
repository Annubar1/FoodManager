from database_manager import Database
from helper import create_food_item
from tests.test_database import TEST_ITEMS

def main():
    db = Database()
    print(TEST_ITEMS[0])
    db.add_food_items([TEST_ITEMS[0]])
    print(db.get_food_items())






if __name__ == "__main__":
    main()
