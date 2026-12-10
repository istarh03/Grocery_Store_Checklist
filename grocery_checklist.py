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


def add_item(grocery_list):
    """Ask the user for an item name and add it as not yet checked off."""
    item_name = input("Enter the item to add: ").strip().lower()

    if item_name == "":
        print("Item name cannot be empty.")
    elif item_name in grocery_list:
        print(f"{item_name} is already on the list.")
    else:
        grocery_list[item_name] = False
        print(f"Added {item_name}.")


def view_list(grocery_list):
    """Print every item on the list with a checkmark if it is checked off."""
    if not grocery_list:
        print("Your list is empty.")
    else:
        print("\nYour grocery list:")
        for item_name, is_checked in grocery_list.items():
            if is_checked:
                print(f"  [x] {item_name}")
            else:
                print(f"  [ ] {item_name}")


def check_off_item(grocery_list):
    """Ask the user for an item name and mark it as checked off."""
    item_name = input("Enter the item to check off: ").strip().lower()

    if item_name not in grocery_list:
        print(f"{item_name} is not on the list.")
    elif grocery_list[item_name]:
        print(f"{item_name} is already checked off.")
    else:
        grocery_list[item_name] = True
        print(f"Checked off {item_name}.")


def remove_item(grocery_list):
    """Ask the user for an item name and remove it from the list."""
    item_name = input("Enter the item to remove: ").strip().lower()

    if item_name in grocery_list:
        del grocery_list[item_name]
        print(f"Removed {item_name}.")
    else:
        print(f"{item_name} is not on the list.")


def main():
    """Run the menu loop until the user chooses to quit."""
    running = True
    grocery_list = {}
    while running:
        show_menu()
        choice = input("Choose an option (1-5): ")

        if choice == "5":
            print("Goodbye!")
            running = False
        elif choice == "1":
            add_item(grocery_list)
        elif choice == "2":
            view_list(grocery_list)
        elif choice == "3":
            check_off_item(grocery_list)
        elif choice == "4":
            remove_item(grocery_list)
        else:
            print("Please enter a number from 1 to 5.")


main()