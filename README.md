# Food Pantry Inventory Tracker

**Course:** SDEV 220 - Final Project
**Team:** Francisco Huesca, sole team member and project leader
**Client:** Local Food Pantry, a non-profit that collects and distributes food to community members

A simple Python desktop application (Tkinter) that helps pantry volunteers track food donations, record food given out, and see what is running low.

## How to run

1. Install Python 3 (tkinter is included with the standard installer from python.org).
2. Download or clone this repository into one folder.
3. Open a terminal in that folder and run:

```
python main.py
```
(On Mac/Linux you may need `python3 main.py`.)

The program starts with 10 sample items already loaded (from `pantry_data.json`). Every change is saved automatically.

## Features

- **Add donated items** (name, category from a dropdown, quantity). Adding a name that already exists adds to its quantity.
- **Add stock / give out** items: click a row, type an amount, press a button.
- **Remove** an item (asks for confirmation).
- **Search** inventory by part of a name.
- **Low-stock highlighting**: items with 10 or fewer are shown in red and marked LOW. "Show Low Stock" lists only those.
- **Category totals** (calculated with a dictionary).
- **Saves automatically** to `pantry_data.json`, so data is still there next time.
- **Error handling**: blank names, letters or negative numbers, giving out more than is on hand, no row selected, and a damaged data file all show a friendly message instead of crashing.

## Files

| File | Purpose |
|------|---------|
| `main.py` | Starts the program |
| `food_item.py` | Class `FoodItem` - one item's data |
| `inventory.py` | Class `Inventory` - list of items, search, low stock, totals, save/load |
| `pantry_app.py` | Class `PantryApp` - the Tkinter GUI |
| `test_inventory.py` | 19 automated tests (`python test_inventory.py`) |
| `pantry_data.json` | Saved inventory data (sample data included) |
| `docs/` | Proposal, UML class diagram, report of results with sample output, screenshots |

## Collections used

- **List:** `Inventory.items` holds all `FoodItem` objects
- **Tuple:** `CATEGORIES` in `pantry_app.py` (dropdown choices)
- **Dictionary:** `Inventory.category_totals()` returns totals per category; each item is also converted to a dictionary with `to_dict()` for saving

## Documentation

- [Proposal](docs/PROPOSAL.md)
- [UML class diagram](docs/UML_Class_Diagram.png)
- [Report of results with sample output](docs/REPORT.md)
