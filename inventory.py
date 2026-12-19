"""
inventory.py
CLASS 2: Inventory
Manages the whole collection of FoodItem objects (add, remove, search, save...).
Collections used here:
  - a LIST of FoodItem objects (self.items)
  - a DICTIONARY of category totals (category_totals method)
"""

import json
import os

from food_item import FoodItem


class Inventory:
    """Holds every FoodItem in the pantry and does all the 'work' with them."""

    def __init__(self, low_stock_limit=10):
        self.items = []                         # LIST of FoodItem objects
        self.low_stock_limit = low_stock_limit  # at or below this = "low"

    def find_item(self, name):
        """Return the item with this name (ignores upper/lower case), or None."""
        for item in self.items:
            if item.name.lower() == name.strip().lower():
                return item
        return None

    def add_item(self, item):
        """Add a new item. If the name already exists, add to its quantity instead."""
        existing = self.find_item(item.name)
        if existing is not None:
            existing.quantity += item.quantity
        else:
            self.items.append(item)

    def remove_item(self, name):
        """Delete an item completely."""
        item = self.find_item(name)
        if item is None:
            raise ValueError(f"'{name}' was not found in the inventory.")
        self.items.remove(item)

    def update_quantity(self, name, change):
        """Change an item's quantity. Use a positive number to add, negative to give out."""
        item = self.find_item(name)
        if item is None:
            raise ValueError(f"'{name}' was not found in the inventory.")
        new_quantity = item.quantity + change
        if new_quantity < 0:
            raise ValueError(
                f"Cannot give out {-change}. Only {item.quantity} of '{item.name}' on hand."
            )
        item.quantity = new_quantity

    def search(self, text):
        """Return a list of items whose name contains the search text."""
        text = text.strip().lower()
        results = []
        for item in self.items:
            if text in item.name.lower():
                results.append(item)
        return results

    def get_low_stock(self):
        """Return a list of items that are at or below the low-stock limit."""
        low_items = []
        for item in self.items:
            if item.quantity <= self.low_stock_limit:
                low_items.append(item)
        return low_items

    def category_totals(self):
        """Return a DICTIONARY like {'Canned Goods': 40, 'Grains & Pasta': 25}."""
        totals = {}
        for item in self.items:
            totals[item.category] = totals.get(item.category, 0) + item.quantity
        return totals

    def save(self, filename):
        """Save every item to a JSON file."""
        data = [item.to_dict() for item in self.items]
        with open(filename, "w") as file:
            json.dump(data, file, indent=4)

    def load(self, filename):
        """Load items from a JSON file. Returns how many items were loaded."""
        if not os.path.exists(filename):
            return 0  # first run: no file yet, start empty
        try:
            with open(filename, "r") as file:
                data = json.load(file)
            loaded = []
            for entry in data:
                loaded.append(FoodItem(entry["name"], entry["category"], entry["quantity"]))
        except (json.JSONDecodeError, KeyError, TypeError, ValueError):
            raise ValueError("The saved data file is damaged and could not be read.")
        self.items = loaded
        return len(self.items)
