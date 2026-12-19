"""
food_item.py
CLASS 1: FoodItem
Stores the information for ONE food item in the pantry.
"""


class FoodItem:
    """One food item, such as 'Canned Corn' (Canned Goods) with 24 on the shelf."""

    def __init__(self, name, category, quantity):
        # Clean up the name by removing extra spaces at the start and end
        name = str(name).strip()

        # Error checking: a bad item should never be created
        if name == "":
            raise ValueError("Item name cannot be blank.")
        if not isinstance(quantity, int) or quantity < 0:
            raise ValueError("Quantity must be a whole number, 0 or more.")

        self.name = name
        self.category = category
        self.quantity = quantity

    def to_dict(self):
        """Turn this item into a dictionary so it can be saved in a JSON file."""
        return {
            "name": self.name,
            "category": self.category,
            "quantity": self.quantity,
        }

    def __str__(self):
        """What you see when you print() an item."""
        return f"{self.name} ({self.category}): {self.quantity}"
