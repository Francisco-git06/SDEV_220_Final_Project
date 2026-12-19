# Report of Results - Food Pantry Inventory Tracker

**Course:** SDEV 220 Final Project
**Author:** [Your Name] (sole team member and project leader)

## 1. Summary
The Food Pantry Inventory Tracker is a Python desktop application built with Tkinter for a non-profit food pantry. It was tested two ways: (1) 19 automated unit tests on the `FoodItem` and `Inventory` classes, and (2) a full run of the real graphical interface that clicked every button, including deliberately bad input. All tests passed and no syntax or runtime errors occurred.

## 2. Class Diagram
![UML Class Diagram](UML_Class_Diagram.png)

The system uses three classes:
- **FoodItem** - stores one item's name, category and quantity and checks that they are valid.
- **Inventory** - keeps a **list** of FoodItem objects and handles adding, removing, searching, low-stock checks, category totals (a **dictionary**), and saving/loading JSON.
- **PantryApp** - the Tkinter window. It uses a **tuple** (`CATEGORIES`) for the dropdown and calls Inventory to do the work.

## 3. How the Requirements Were Met

| Requirement | How it is met |
|---|---|
| Graphical user-friendly interface interacting with 3+ classes | Tkinter window (`PantryApp`) that creates `FoodItem` objects and calls `Inventory` methods |
| Uses collections (lists, tuples, dictionaries) | List: `Inventory.items`. Tuple: `CATEGORIES`. Dictionary: `category_totals()` and `to_dict()` |
| No syntax or runtime errors, correct results | 19 unit tests + full GUI run passed (see sections 5 and 6) |
| Documentation: proposal, class diagram, report with sample output | `docs/PROPOSAL.md`, `docs/UML_Class_Diagram.png`, this report |
| Code shared on GitHub | This repository |
| Kanban board | Trello board (link in the proposal) |

## 4. Screenshots

**Program start (10 sample items loaded, low-stock rows in red):**
![Main window](screenshots/01_main_window.png)

**After adding "Canned Peas" (15):**
![Item added](screenshots/02_item_added.png)

**Searching for "canned":**
![Search](screenshots/03_search_canned.png)

**Show Low Stock:**
![Low stock](screenshots/04_low_stock.png)

**After several changes (stock added, items given out, one item removed):**
![After changes](screenshots/05_after_changes.png)

## 5. Sample Output - Automated Unit Tests
Command: `python test_inventory.py`

```
test_blank_name_rejected (__main__.TestFoodItem.test_blank_name_rejected) ... ok
test_creates_item (__main__.TestFoodItem.test_creates_item) ... ok
test_negative_quantity_rejected (__main__.TestFoodItem.test_negative_quantity_rejected) ... ok
test_non_integer_quantity_rejected (__main__.TestFoodItem.test_non_integer_quantity_rejected) ... ok
test_to_dict (__main__.TestFoodItem.test_to_dict) ... ok
test_add_duplicate_combines_quantity (__main__.TestInventory.test_add_duplicate_combines_quantity) ... ok
test_add_new_item (__main__.TestInventory.test_add_new_item) ... ok
test_add_stock (__main__.TestInventory.test_add_stock) ... ok
test_cannot_give_out_more_than_on_hand (__main__.TestInventory.test_cannot_give_out_more_than_on_hand) ... ok
test_category_totals_dictionary (__main__.TestInventory.test_category_totals_dictionary) ... ok
test_give_out (__main__.TestInventory.test_give_out) ... ok
test_load_damaged_file_raises (__main__.TestInventory.test_load_damaged_file_raises) ... ok
test_load_missing_file_is_ok (__main__.TestInventory.test_load_missing_file_is_ok) ... ok
test_low_stock (__main__.TestInventory.test_low_stock) ... ok
test_remove_item (__main__.TestInventory.test_remove_item) ... ok
test_remove_missing_item_raises (__main__.TestInventory.test_remove_missing_item_raises) ... ok
test_save_and_load (__main__.TestInventory.test_save_and_load) ... ok
test_search_no_match (__main__.TestInventory.test_search_no_match) ... ok
test_search_partial_and_case_insensitive (__main__.TestInventory.test_search_partial_and_case_insensitive) ... ok

----------------------------------------------------------------------
Ran 19 tests in 0.002s

OK
```

## 6. Sample Output - Full GUI Test Run
Every button was used, including bad input. Error messages shown here are the pop-up messages the user sees.

```
=== 1. Program starts and loads saved data
Rows shown: 10
Status bar: Loaded 10 item(s).

=== 2. Add a new item: Canned Peas / Canned Goods / 15
Status bar: Added 15 x Canned Peas.
Rows shown: 11

=== 3. Give out 5 Spaghetti (30 -> 25)
Spaghetti now: ('Spaghetti', 'Grains & Pasta', 25, 'OK')
Status bar: Gave out 5 of Spaghetti.

=== 4. Add 20 Canned Black Beans (8 -> 28, LOW goes away)
Beans now: ('Canned Black Beans', 'Canned Goods', 28, 'OK')

=== 5. ERROR TEST: give out 10 Diapers when only 3 exist
[showerror] Cannot Update: Cannot give out 10. Only 3 of 'Diapers (size 4)' on hand.
Diapers still: ('Diapers (size 4)', 'Baby & Hygiene', 3, 'LOW')

=== 6. ERROR TEST: letters in quantity box
[showerror] Invalid Input: Quantity must be a whole number (like 5).

=== 7. ERROR TEST: blank name
[showerror] Invalid Input: Item name cannot be blank.

=== 8. ERROR TEST: negative quantity
[showerror] Invalid Input: Quantity must be 0 or more.

=== 9. ERROR TEST: no row selected
[showinfo] No Item Selected: Please click an item in the table first.

=== 10. ERROR TEST: blank search
[showinfo] Search: Type part of an item name to search.

=== 11. Search for 'canned'
   ('Canned Corn', 'Canned Goods', 42, 'OK')
   ('Canned Black Beans', 'Canned Goods', 28, 'OK')
   ('Canned Tuna', 'Meat & Protein', 25, 'OK')
   ('Canned Peas', 'Canned Goods', 15, 'OK')
Status bar: Found 4 item(s) matching 'canned'.

=== 12. Show Low Stock
   ('White Rice (1 lb)', 'Grains & Pasta', 5, 'LOW')
   ('Shelf-Stable Milk', 'Dairy & Eggs', 9, 'LOW')
   ('Diapers (size 4)', 'Baby & Hygiene', 3, 'LOW')
Status bar: 3 item(s) at or below 10.

=== 13. Category Totals (dictionary)
[showinfo] Category Totals: Baby & Hygiene: 3
Beverages: 14
Canned Goods: 85
Dairy & Eggs: 9
Grains & Pasta: 30
Meat & Protein: 25
Other: 18
Produce: 12

=== 14. Remove Peanut Butter
Peanut Butter present? False
[askyesno] Confirm Remove: Remove 'Peanut Butter' from the inventory?

=== 15. Close and reopen: data is saved
Rows after reopening: 10
Status bar: Loaded 10 item(s).
Canned Peas saved? True

ALL GUI CHECKS COMPLETED WITHOUT ERRORS
```

## 7. Conclusion
The system does everything promised in the proposal: add, update, remove, search, highlight low stock, show category totals, and save data between sessions. Invalid input is handled with clear messages and never crashes the program.

**Possible future improvements (not part of this project's scope):** expiration dates, a printable report, and multiple user logins.
