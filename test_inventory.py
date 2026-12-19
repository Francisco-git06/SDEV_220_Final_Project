"""
test_inventory.py
Automated tests for FoodItem and Inventory.
Run with:  python test_inventory.py
"""

import os
import tempfile
import unittest

from food_item import FoodItem
from inventory import Inventory


class TestFoodItem(unittest.TestCase):
    def test_creates_item(self):
        item = FoodItem("  Rice ", "Grains & Pasta", 5)
        self.assertEqual(item.name, "Rice")  # spaces trimmed
        self.assertEqual(item.quantity, 5)

    def test_blank_name_rejected(self):
        with self.assertRaises(ValueError):
            FoodItem("   ", "Other", 3)

    def test_negative_quantity_rejected(self):
        with self.assertRaises(ValueError):
            FoodItem("Rice", "Other", -1)

    def test_non_integer_quantity_rejected(self):
        with self.assertRaises(ValueError):
            FoodItem("Rice", "Other", "abc")

    def test_to_dict(self):
        self.assertEqual(FoodItem("Rice", "Other", 2).to_dict(),
                         {"name": "Rice", "category": "Other", "quantity": 2})


class TestInventory(unittest.TestCase):
    def setUp(self):
        self.inv = Inventory(low_stock_limit=10)
        self.inv.add_item(FoodItem("Corn", "Canned Goods", 20))
        self.inv.add_item(FoodItem("Beans", "Canned Goods", 4))
        self.inv.add_item(FoodItem("Pasta", "Grains & Pasta", 15))

    def test_add_new_item(self):
        self.assertEqual(len(self.inv.items), 3)

    def test_add_duplicate_combines_quantity(self):
        self.inv.add_item(FoodItem("corn", "Canned Goods", 5))
        self.assertEqual(len(self.inv.items), 3)
        self.assertEqual(self.inv.find_item("Corn").quantity, 25)

    def test_remove_item(self):
        self.inv.remove_item("Beans")
        self.assertIsNone(self.inv.find_item("Beans"))

    def test_remove_missing_item_raises(self):
        with self.assertRaises(ValueError):
            self.inv.remove_item("Nothing")

    def test_give_out(self):
        self.inv.update_quantity("Corn", -5)
        self.assertEqual(self.inv.find_item("Corn").quantity, 15)

    def test_add_stock(self):
        self.inv.update_quantity("Corn", 10)
        self.assertEqual(self.inv.find_item("Corn").quantity, 30)

    def test_cannot_give_out_more_than_on_hand(self):
        with self.assertRaises(ValueError):
            self.inv.update_quantity("Beans", -5)
        self.assertEqual(self.inv.find_item("Beans").quantity, 4)  # unchanged

    def test_search_partial_and_case_insensitive(self):
        results = self.inv.search("PA")
        self.assertEqual([i.name for i in results], ["Pasta"])

    def test_search_no_match(self):
        self.assertEqual(self.inv.search("zzz"), [])

    def test_low_stock(self):
        self.assertEqual([i.name for i in self.inv.get_low_stock()], ["Beans"])

    def test_category_totals_dictionary(self):
        self.assertEqual(self.inv.category_totals(),
                         {"Canned Goods": 24, "Grains & Pasta": 15})

    def test_save_and_load(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "data.json")
            self.inv.save(path)
            new_inv = Inventory()
            self.assertEqual(new_inv.load(path), 3)
            self.assertEqual(new_inv.find_item("Pasta").quantity, 15)

    def test_load_missing_file_is_ok(self):
        self.assertEqual(Inventory().load("no_such_file.json"), 0)

    def test_load_damaged_file_raises(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "bad.json")
            with open(path, "w") as f:
                f.write("{ this is not valid json")
            with self.assertRaises(ValueError):
                Inventory().load(path)


if __name__ == "__main__":
    unittest.main(verbosity=2)
