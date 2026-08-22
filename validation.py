"""
validation.py

Contains functions used to validate user input.
"""


# Prompts the user for a menu choice and determines whether it is valid.
def get_menu_choice(menu_options):

    # The next line retrieves the inputted option and stores it
    # in the variable called menu_choice.
    menu_choice = input("\nEnter your selection (1-3): ")

    if menu_choice in menu_options:
        return menu_choice

    print()
    print("Error: Invalid choice selected.")
    print()
    return None