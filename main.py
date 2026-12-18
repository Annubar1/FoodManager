from constants import FOOD_ITEMS_FP
from data_structs import FoodItem
from database_manager import Database
from helper import print_food_item
from save_manager import load_from_file, save_to_file
from tests import run_tests


def main():

    list_of_items = run_tests()

    for item in list_of_items:
        print_food_item(item)


if __name__ == "__main__":
    main()
