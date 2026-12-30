import customtkinter as ctk

from data_structs import FoodItem
from database_manager import Database
from gui.components.create_single_components import (
    add_button,
    add_entry,
    add_label,
    make_clickable,
)
from helper import create_food_item

# Run with: uv run python -m gui.app


ctk.set_appearance_mode("dark")  # "light", "dark" or "system"
ctk.set_default_color_theme("blue")  # "blue", "dark-blue", "green" or "gold"


class FoodItemCard(ctk.CTkFrame):
    def __init__(self, master, value: FoodItem, on_click = None) -> None:
        super().__init__(master)
        self.grid_columnconfigure(0, weight=1)
        if value["amount"] >= value["threshold"]:
            self.configure(fg_color="green")
        else:
            self.configure(fg_color="red")

        self.value = value
        self.on_click = on_click

        make_clickable(self, self.handle_click)

        add_label(self, text=value["name"], row=0, column=0, columnspan=3, on_click=self.handle_click)
        add_label(self, text="Amount:", row=1, column=0, on_click=self.handle_click)
        add_label(self, text=value["amount"], row=1, column=1, padx=(10,0), on_click=self.handle_click)
        add_label(self, text=f" {value["unit"]}", row=1, column=2, padx=(0,10), on_click=self.handle_click)
        add_label(self, text="Threshold:", row=2, column=0, on_click=self.handle_click)
        add_label(self, text=value["threshold"], row=2, column=1, padx=(10,0), on_click=self.handle_click)
        add_label(self, text=f" {value["unit"]}", row=2, column=2, padx=(0,10), on_click=self.handle_click)


    def handle_click(self, event) -> None:
        if self.on_click:
            self.on_click(self.value)



class FoodItemList(ctk.CTkScrollableFrame):
    def __init__(self, master, values: list[FoodItem]) -> None:
        super().__init__(master)
        self.grid_columnconfigure(0, weight=1)
        self.values = values
        self.food_carts: list[FoodItemCard] = []

        for i, value in enumerate(self.values):
            card = FoodItemCard(self, value, master.update_detailed_pane)
            card.grid(row=i, column=0, padx=(10, 0), pady=(10, 0), sticky="ew")
            self.food_carts.append(card)


class DetailedPane(ctk.CTkFrame):
    def __init__(self, master, value: FoodItem, title: str, on_save, update_list, on_delete) -> None:
        super().__init__(master)

        self.grid_columnconfigure(0, weight=1)
        self.configure(fg_color="green")

        self.master = master
        self.value = value.copy()
        self.on_save = on_save
        self.update_list = update_list
        self.on_delete = on_delete

        add_label(self, text=title, row=0, column=0, columnspan=3)
        self.name = add_entry(self, text=value["name"], row=1, column=0, columnspan=3)
        add_label(self, text="Amount:", row=2, column=0)
        self.amount = add_entry(self, text=value["amount"], row=2, column=1, padx=(10,0))
        self.unit = add_entry(self, text=f" {value["unit"]}", row=2, column=2, padx=(0,10))
        add_label(self, text="Threshold:", row=3, column=0)
        self.threshold = add_entry(self, text=value["threshold"], row=3, column=1, padx=(10,0))
        add_label(self, text=f" {value["unit"]}", row=3, column=2, padx=(0,10))

        add_button(self, text="Save", command=self.handle_save, row=4, column=0)
        add_button(self, text="Delete", command=self.handle_delete, row=5, column=0)


    def handle_save(self) -> None:
        name = self.name.get().strip()
        amount = self.amount.get()
        unit = self.unit.get().strip()
        threshold = self.threshold.get()

        self.value["name"] = name if name != "" else self.value["name"]
        self.value["amount"] = float(amount) if amount != "" else self.value["amount"]
        self.value["unit"] = unit if unit != "" else self.value["unit"]
        self.value["threshold"] = float(threshold) if threshold != "" else self.value["threshold"]
        self.on_save(self.value)
        self.update_list()


    def handle_delete(self) -> None:
        self.on_delete(self.value["id"])
        self.update_list()
        self.destroy()



class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Food Manager")
        self.geometry("900x600")
        self.grid_columnconfigure((0, 1, 2), weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.db = Database()

        self.draw_food_list()

        add_label(self, text="Inventory", row=0, column=0)
        add_button(self, text="Add", command=self.add_item, row=1, column=0)


    def draw_food_list(self) -> None:
        food_item_list = FoodItemList(self, self.db.get_food_items())
        food_item_list.grid(row=0, column=1, padx=(10, 10), pady=(10, 10), sticky="nsew")


    def update_detailed_pane(self, item: FoodItem, title: str = "Detailed View") -> None:
        detailed_pane = DetailedPane(self, item, title, self.save_changes, self.draw_food_list, self.delete_item)
        detailed_pane.grid(row=0, column=2, padx=(10, 10), pady=(10, 10), sticky="nsew")


    def save_changes(self, food_item: FoodItem):
        if food_item["id"] is not None:
            self.db.update_food_item(food_id=food_item["id"], name=food_item["name"], amount=food_item["amount"], unit=food_item["unit"], threshold=food_item["threshold"])
        else:
            self.db.add_food_items([food_item])


    def add_item(self) -> None:
        self.update_detailed_pane(create_food_item(name="Name", unit="Unit"), title="Add new Item")


    def delete_item(self, food_id: int) -> None:
        self.db.delete_food_item(food_id)


app = App()
app.mainloop()
