import json
from typing import Any

from data_structs import FoodItem, Tags


#IN: FoodItem,
# OUT: FoodItem,

def save_to_file(data: FoodItem | Any, fp):
    if "tags" in data:
        new_tags = []
        for tag in data["tags"]:
            new_tags.append(tag.value)
        data["tags"] = new_tags

    with open(fp, "w") as f:
        json.dump(data, f, indent=4)

def load_from_file(fp) -> list[FoodItem | Any]:
    with open(fp, "r") as f:
        data =  json.load(f)

    if "tags" in data[0]:
        for item in data:
            new_tags = []
            for tag in item["tags"]:
                new_tags.append(Tags(tag))
            item["tags"] = new_tags

    return data
