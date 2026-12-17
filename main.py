from constants import FOOD_ITEMS_FP
from data_structs import FoodItem
from helper import FoodManager, print_food_item
from save_manager import load_from_file, save_to_file
from tests import test1


def main():
    food_manager = FoodManager()
    list_of_items = test1(food_manager)

    save_to_file(list_of_items, FOOD_ITEMS_FP)
    list_of_items = load_from_file(FOOD_ITEMS_FP)

    for item in list_of_items:
        print_food_item(item)


if __name__ == "__main__":
    main()
