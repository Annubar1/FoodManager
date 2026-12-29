import customtkinter as ctk

from data_structs import FoodItem
from database_manager import Database
from gui.components.create_single_components import (
    create_entry,
    create_label,
    make_clickable,
)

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

        create_label(self, text=value["name"], row=0, column=0, columnspan=3, on_click=self.handle_click)
        create_label(self, text="Amount:", row=1, column=0, on_click=self.handle_click)
        create_label(self, text=value["amount"], row=1, column=1, padx=(10,0), on_click=self.handle_click)
        create_label(self, text=f" {value["unit"]}", row=1, column=2, padx=(0,10), on_click=self.handle_click)
        create_label(self, text="Threshold:", row=2, column=0, on_click=self.handle_click)
        create_label(self, text=value["threshold"], row=2, column=1, padx=(10,0), on_click=self.handle_click)
        create_label(self, text=f" {value["unit"]}", row=2, column=2, padx=(0,10), on_click=self.handle_click)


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
    def __init__(self, master, value: FoodItem, on_save, update_list) -> None:
        super().__init__(master)

        self.grid_columnconfigure(0, weight=1)
        self.configure(fg_color="green")

        self.master = master
        self.value = value.copy()
        self.on_save = on_save
        self.update_list = update_list


        self.name = create_entry(self, text=value["name"], row=0, column=0, columnspan=3)
        create_label(self, text="Amount:", row=1, column=0)
        self.amount = create_entry(self, text=value["amount"], row=1, column=1, padx=(10,0))
        self.unit = create_entry(self, text=f" {value["unit"]}", row=1, column=2, padx=(0,10))
        create_label(self, text="Threshold:", row=2, column=0)
        self.threshold = create_entry(self, text=value["threshold"], row=2, column=1, padx=(10,0))
        create_label(self, text=f" {value["unit"]}", row=2, column=2, padx=(0,10))


        save_button = ctk.CTkButton(self, text="Save", command=self.handle_save)
        save_button.grid(row=3, column=0, padx=(10, 10), pady=(10, 10))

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


class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Food Manager")
        self.geometry("900x600")
        self.grid_columnconfigure((0, 1, 2), weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.db = Database()

        self.draw_food_list()

    def draw_food_list(self) -> None:
        food_item_list = FoodItemList(self, self.db.get_food_items())
        food_item_list.grid(row=0, column=1, padx=(10, 10), pady=(10, 10), sticky="nsew")


    def update_detailed_pane(self, item: FoodItem) -> None:
        detailed_pane = DetailedPane(self, item, self.save_changes, self.draw_food_list)
        detailed_pane.grid(row=0, column=2, padx=(10, 10), pady=(10, 10), sticky="nsew")


    def save_changes(self, food_item: FoodItem) -> bool:
        if food_item["id"] is not None:
            self.db.update_food_item(food_id=food_item["id"], name=food_item["name"], amount=food_item["amount"], unit=food_item["unit"], threshold=food_item["threshold"])
            return True
        else:
            print("ERROR, ID missing") #show actually a error message in the GUI here
            return False


app = App()
app.mainloop()
