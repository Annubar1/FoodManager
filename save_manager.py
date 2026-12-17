import json

from data_structs import FoodItem, Tags


def save_to_file(data, fp):
    if "tags" in data:
        new_tags = []
        for tag in data["tags"]:
            new_tags.append(tag.value)
        data["tags"] = new_tags

    with open(fp, "w") as f:
        json.dump(data, f, indent=4)

def load_from_file(fp) -> list[FoodItem]:
    with open(fp, "r") as f:
        data =  json.load(f)

    if "tags" in data[0]:
        for item in data:
            new_tags = []
            for tag in item["tags"]:
                new_tags.append(Tags(tag))
            item["tags"] = new_tags

    return data
