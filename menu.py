"""
menu.py

Contains functions and data used to display the application's menu.
"""

MENU_OPTIONS = {
    "1": "Input Data",
    "2": "View Current Data",
    "3": "Generate Report",
}


def display_menu(student_id):
    """Displays the main application menu."""

    print()
    print(f"{student_id} Spreadsheet Automation Menu")
    print()
    print("+--------------------------------------+")
    print("|          APPLICATION MENU            |")
    print("+--------------------------------------+")

    for option_number, option_name in MENU_OPTIONS.items():
        print(f"| {option_number}. {option_name:<33} |")

    print("+--------------------------------------+")