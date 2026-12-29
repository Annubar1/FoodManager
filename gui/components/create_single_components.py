import customtkinter as ctk


def create_label(app, text, row: int, column: int, padx: tuple[int, int]=(10,10), pady: tuple[int, int]=(10,10), sticky: str="ew", columnspan: int=1, on_click=None) -> None:
    label = ctk.CTkLabel(app, text=str(text), fg_color="grey")
    label.grid(row=row, column=column, padx=padx, pady=pady, sticky=sticky, columnspan=columnspan)
    if on_click:
        make_clickable(label, on_click)


def make_clickable(widget, on_click) -> None:
    if on_click:
        widget.bind("<Button-1>", on_click)


def create_entry(app, text, row: int, column: int, padx: tuple[int, int]=(10,10), pady: tuple[int, int]=(10,10), sticky: str="ew", columnspan: int=1, on_click=None) -> ctk.CTkEntry:
    label = ctk.CTkEntry(app, placeholder_text=str(text), fg_color="grey", placeholder_text_color="white")
    label.grid(row=row, column=column, padx=padx, pady=pady, sticky=sticky, columnspan=columnspan)
    return label
