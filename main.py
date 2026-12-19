"""
main.py
Run this file to start the Food Pantry Inventory Tracker:
    python main.py
"""

import tkinter as tk

from pantry_app import PantryApp


def main():
    root = tk.Tk()
    PantryApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
