"""
validation.py

Contains functions used to validate user input.
"""


def get_menu_choice():
    """
    Prompts the user until a valid menu option is entered.
    """

    while True:

        # The next line retrieves the inputted option and stores into the variable called menu_choice.
        menu_choice = input("\nEnter your selection (1-3): ")

        if menu_choice in ("1", "2", "3"):
            return menu_choice

        print("\nError: Invalid menu selection. Please enter 1, 2, or 3.")