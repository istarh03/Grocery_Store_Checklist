"""
Program Name: Grocery_Store_Checklist
Author: Istar Hagi
Purpose: A command-line grocery checklist where the user can add, view,
    check off, and remove items.
Starter Code/Resources: No starter code. Built using concepts from
    Python Crash Course, Chapters 1-7.
Date: December 9, 2026
"""

def show_menu():
    """Print the list of choices the user can pick from."""
    print("\n--- Grocery Store Checklist ---")
    print("1. Add an item")
    print("2. View the list")
    print("3. Check off an item")
    print("4. Remove an item")
    print("5. Quit")


def main():
    """Run the menu loop until the user chooses to quit."""
    running = True
    while running:
        show_menu()
        choice = input("Choose an option (1-5): ")

        if choice == "5":
            print("Goodbye!")
            running = False
        elif choice in ("1", "2", "3", "4"):
            print("That feature is coming soon.")
        else:
            print("Please enter a number from 1 to 5.")


main()