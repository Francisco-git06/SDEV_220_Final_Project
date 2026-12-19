"""
pantry_app.py
CLASS 3: PantryApp
The graphical user interface (GUI), built with Tkinter.
It shows the window and calls the Inventory class to do the real work.
Collection used here: a TUPLE of category choices for the dropdown menu.
"""

import os
import tkinter as tk
from tkinter import ttk, messagebox

from food_item import FoodItem
from inventory import Inventory

# TUPLE: a fixed list of choices that never changes while the program runs
CATEGORIES = (
    "Canned Goods",
    "Grains & Pasta",
    "Produce",
    "Dairy & Eggs",
    "Meat & Protein",
    "Beverages",
    "Snacks",
    "Baby & Hygiene",
    "Other",
)

# The data file is saved in the same folder as this program
DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pantry_data.json")


class PantryApp:
    """The window the volunteers use."""

    def __init__(self, root):
        self.root = root
        self.inventory = Inventory(low_stock_limit=10)

        # Load saved data (if the file is damaged, warn and start empty)
        try:
            self.inventory.load(DATA_FILE)
        except ValueError as error:
            messagebox.showwarning("Data Problem", str(error) + "\nStarting with an empty inventory.")

        self.build_window()
        self.refresh_table()
        self.set_status(f"Loaded {len(self.inventory.items)} item(s).")

    # ------------------------------------------------------------------
    # Building the window
    # ------------------------------------------------------------------
    def build_window(self):
        """Create every label, entry box, button and the table."""
        self.root.title("Food Pantry Inventory Tracker")
        self.root.geometry("900x640")
        self.root.minsize(880, 600)

        tk.Label(self.root, text="Food Pantry Inventory Tracker",
                 font=("Arial", 18, "bold")).pack(pady=(10, 5))

        # ---- Add new item section ----
        add_frame = ttk.LabelFrame(self.root, text="Add Donated Item")
        add_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(add_frame, text="Name:").grid(row=0, column=0, padx=5, pady=8)
        self.name_entry = ttk.Entry(add_frame, width=22)
        self.name_entry.grid(row=0, column=1, padx=5)

        ttk.Label(add_frame, text="Category:").grid(row=0, column=2, padx=5)
        self.category_box = ttk.Combobox(add_frame, values=CATEGORIES, state="readonly", width=16)
        self.category_box.current(0)
        self.category_box.grid(row=0, column=3, padx=5)

        ttk.Label(add_frame, text="Quantity:").grid(row=0, column=4, padx=5)
        self.quantity_entry = ttk.Entry(add_frame, width=7)
        self.quantity_entry.grid(row=0, column=5, padx=5)

        ttk.Button(add_frame, text="Add Item", command=self.add_clicked).grid(row=0, column=6, padx=8)

        # ---- Search section ----
        search_frame = ttk.LabelFrame(self.root, text="Search / View")
        search_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(search_frame, text="Item name:").grid(row=0, column=0, padx=5, pady=8)
        self.search_entry = ttk.Entry(search_frame, width=22)
        self.search_entry.grid(row=0, column=1, padx=5)
        ttk.Button(search_frame, text="Search", command=self.search_clicked).grid(row=0, column=2, padx=5)
        ttk.Button(search_frame, text="Show All", command=self.show_all_clicked).grid(row=0, column=3, padx=5)
        ttk.Button(search_frame, text="Show Low Stock", command=self.low_stock_clicked).grid(row=0, column=4, padx=5)
        ttk.Button(search_frame, text="Category Totals", command=self.totals_clicked).grid(row=0, column=5, padx=5)

        # ---- Table of items ----
        table_frame = ttk.Frame(self.root)
        table_frame.pack(fill="both", expand=True, padx=10, pady=5)

        columns = ("name", "category", "quantity", "status")
        self.table = ttk.Treeview(table_frame, columns=columns, show="headings", selectmode="browse")
        self.table.heading("name", text="Item Name")
        self.table.heading("category", text="Category")
        self.table.heading("quantity", text="Quantity")
        self.table.heading("status", text="Status")
        self.table.column("name", width=230)
        self.table.column("category", width=160)
        self.table.column("quantity", width=90, anchor="center")
        self.table.column("status", width=90, anchor="center")
        self.table.tag_configure("low", background="#ffd6d6", foreground="#8b0000")  # light red row for low stock

        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=scrollbar.set)
        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # ---- Update selected item section ----
        update_frame = ttk.LabelFrame(self.root, text="Selected Item (click a row in the table first)")
        update_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(update_frame, text="Amount:").grid(row=0, column=0, padx=5, pady=8)
        self.amount_entry = ttk.Entry(update_frame, width=8)
        self.amount_entry.grid(row=0, column=1, padx=5)
        ttk.Button(update_frame, text="Add Stock (+)", command=self.add_stock_clicked).grid(row=0, column=2, padx=5)
        ttk.Button(update_frame, text="Give Out (-)", command=self.give_out_clicked).grid(row=0, column=3, padx=5)
        ttk.Button(update_frame, text="Remove Item", command=self.remove_clicked).grid(row=0, column=4, padx=15)

        # ---- Status bar at the bottom ----
        self.status_label = ttk.Label(self.root, text="", relief="sunken", anchor="w")
        self.status_label.pack(fill="x", side="bottom")

    # ------------------------------------------------------------------
    # Helper methods
    # ------------------------------------------------------------------
    def set_status(self, message):
        """Show a short message in the bar at the bottom of the window."""
        self.status_label.config(text="  " + message)

    def get_whole_number(self, text, field_name, minimum):
        """Turn text into a whole number, or show an error and return None."""
        try:
            number = int(text.strip())
        except ValueError:
            messagebox.showerror("Invalid Input", f"{field_name} must be a whole number (like 5).")
            return None
        if number < minimum:
            messagebox.showerror("Invalid Input", f"{field_name} must be {minimum} or more.")
            return None
        return number

    def get_selected_name(self):
        """Return the name of the row the user clicked, or None if nothing is selected."""
        selected = self.table.selection()
        if not selected:
            messagebox.showinfo("No Item Selected", "Please click an item in the table first.")
            return None
        return self.table.item(selected[0])["values"][0]

    def save_data(self):
        """Save the inventory to the JSON file."""
        try:
            self.inventory.save(DATA_FILE)
        except OSError:
            messagebox.showerror("Save Error", "Could not save the data file.")

    def refresh_table(self, items=None):
        """Clear the table and fill it with the given items (or everything)."""
        if items is None:
            items = self.inventory.items
        for row in self.table.get_children():
            self.table.delete(row)
        low_items = self.inventory.get_low_stock()
        for item in items:
            if item in low_items:
                self.table.insert("", "end", values=(item.name, item.category, item.quantity, "LOW"), tags=("low",))
            else:
                self.table.insert("", "end", values=(item.name, item.category, item.quantity, "OK"))

    # ------------------------------------------------------------------
    # Button methods
    # ------------------------------------------------------------------
    def add_clicked(self):
        """Add Item button."""
        quantity = self.get_whole_number(self.quantity_entry.get(), "Quantity", 0)
        if quantity is None:
            return
        try:
            item = FoodItem(self.name_entry.get(), self.category_box.get(), quantity)
        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))
            return
        self.inventory.add_item(item)
        self.save_data()
        self.refresh_table()
        self.set_status(f"Added {quantity} x {item.name}.")
        self.name_entry.delete(0, "end")
        self.quantity_entry.delete(0, "end")
        self.name_entry.focus()

    def change_stock(self, direction):
        """Shared code for Add Stock (direction = 1) and Give Out (direction = -1)."""
        name = self.get_selected_name()
        if name is None:
            return
        amount = self.get_whole_number(self.amount_entry.get(), "Amount", 1)
        if amount is None:
            return
        try:
            self.inventory.update_quantity(name, amount * direction)
        except ValueError as error:
            messagebox.showerror("Cannot Update", str(error))
            return
        self.save_data()
        self.refresh_table()
        self.amount_entry.delete(0, "end")
        if direction == 1:
            self.set_status(f"Added {amount} to {name}.")
        else:
            self.set_status(f"Gave out {amount} of {name}.")

    def add_stock_clicked(self):
        """Add Stock (+) button."""
        self.change_stock(1)

    def give_out_clicked(self):
        """Give Out (-) button."""
        self.change_stock(-1)

    def remove_clicked(self):
        """Remove Item button (asks first so nothing is deleted by accident)."""
        name = self.get_selected_name()
        if name is None:
            return
        if not messagebox.askyesno("Confirm Remove", f"Remove '{name}' from the inventory?"):
            return
        try:
            self.inventory.remove_item(name)
        except ValueError as error:
            messagebox.showerror("Cannot Remove", str(error))
            return
        self.save_data()
        self.refresh_table()
        self.set_status(f"Removed {name}.")

    def search_clicked(self):
        """Search button."""
        text = self.search_entry.get()
        if text.strip() == "":
            messagebox.showinfo("Search", "Type part of an item name to search.")
            return
        results = self.inventory.search(text)
        self.refresh_table(results)
        self.set_status(f"Found {len(results)} item(s) matching '{text.strip()}'.")

    def show_all_clicked(self):
        """Show All button."""
        self.search_entry.delete(0, "end")
        self.refresh_table()
        self.set_status(f"Showing all {len(self.inventory.items)} item(s).")

    def low_stock_clicked(self):
        """Show Low Stock button."""
        low_items = self.inventory.get_low_stock()
        self.search_entry.delete(0, "end")
        self.refresh_table(low_items)
        self.set_status(f"{len(low_items)} item(s) at or below {self.inventory.low_stock_limit}.")

    def totals_clicked(self):
        """Category Totals button: shows the dictionary from Inventory."""
        totals = self.inventory.category_totals()
        if not totals:
            messagebox.showinfo("Category Totals", "The inventory is empty.")
            return
        lines = [f"{category}: {total}" for category, total in sorted(totals.items())]
        messagebox.showinfo("Category Totals", "\n".join(lines))
