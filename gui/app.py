import customtkinter as ctk
from data_structs import FoodItem
from database_manager import Database

# Run with: uv run python -m gui.app


ctk.set_appearance_mode("dark")  # "light", "dark" or "system"
ctk.set_default_color_theme("blue")  # "blue", "dark-blue", "green" or "gold"


class FoodItemCard(ctk.CTkFrame):
    def __init__(self, master, value: FoodItem) -> None:
        super().__init__(master)
        self.grid_columnconfigure((0, 1), weight=1)
        self.value = value

        name = ctk.CTkLabel(self, text=value["name"])
        name.grid(row=0, column=0, padx=(10, 0), pady=(10, 0), sticky="ew", columnspan=2)

        amount = ctk.CTkLabel(self, text=str(value["amount"]))
        amount.grid(row=1, column=0, padx=(10, 0), pady=(10, 0), sticky="ew")

        unit = ctk.CTkLabel(self, text=value["unit"])
        unit.grid(row=1, column=1, padx=(10, 0), pady=(10, 0), sticky="ew")

        threshold = ctk.CTkLabel(self, text=str(value["threshold"]))
        threshold.grid(row=2, column=0, padx=(10, 0), pady=(10, 0), sticky="ew")

        unit = ctk.CTkLabel(self, text=value["unit"])
        unit.grid(row=2, column=1, padx=(10, 0), pady=(10, 0), sticky="ew")


class FoodItemList(ctk.CTkFrame):
    def __init__(self, master, values: list[FoodItem]) -> None:
        super().__init__(master)
        self.grid_columnconfigure(0, weight=1)
        self.values = values

        for i, value in enumerate(self.values):
            card = FoodItemCard(self, value)
            card.grid(row=i, column=0, padx=(10, 0), pady=(10, 0), sticky="ew")



class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Food Manager")
        self.geometry("900x600")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure((0, 1), weight=0)

        db = Database()

        food_item_list = FoodItemList(self, db.get_food_items())
        food_item_list.grid(row=0, column=0, padx=(10, 0), pady=(10, 0), sticky="ew")



    def greet(self, event=None):
        name = self.entry.get().strip()
        if name:
            self.label.configure(text=f"Hello, {name}!")
        else:
            self.label.configure(text="Please enter your name.")


app = App()
app.mainloop()
