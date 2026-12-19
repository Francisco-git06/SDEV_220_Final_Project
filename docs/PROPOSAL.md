# Final Project Proposal

**Team Members:** Francisco Huesca, sole team member
**Project Leader:** Francisco Huesca
**Client:** Local Food Pantry, a non-profit organization that collects food donations and distributes them to community members.

## Purpose of the System
Small pantries often track stock on paper, which leads to counting errors and running out of key items. This system gives staff and volunteers a simple desktop application to:
- Add donated food items with a name, category, and quantity
- Update quantities when items are given out
- Remove items from inventory
- Search inventory by name
- Highlight items that are low in stock

## Scope of the System
A Python desktop application with a graphical interface built in Tkinter.
- **Classes (three):** `FoodItem`, `Inventory`, `PantryApp`
- **Collections:** a list of `FoodItem` objects, a tuple of category options, and a dictionary for category totals
- **Data saving:** inventory is saved to and loaded from a JSON file
- **Error handling:** bad input does not crash the program
- **Documentation:** proposal, class diagram, report of results with sample output
- **Not included:** user logins, databases, online features, barcode scanning, volunteer scheduling

## Project Management
Tasks were tracked on a Trello Kanban board (To Do, In Progress, Testing, Done): (https://trello.com/b/5B0l6wRd/sdev-220-final-project-food-pantry-tracker)
Code is stored in this GitHub repository.
