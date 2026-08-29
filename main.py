"""
main.py

Week 5 Project
Graphing Dynamically Generated Data
Spreadsheet Automation Menu
Richard Southwell3
"""

from datetime import datetime

from menu import MENU_OPTIONS, display_menu
from validation import get_menu_choice
from data_entry import getInput
from file_operations import DATA_FILE, viewData
from reporting import generateReport


# Runs the application and routes the user's menu selection.
def main():

    student_id = "ricsou2676"

    display_menu(student_id)

    menu_choice = get_menu_choice(MENU_OPTIONS)

    if menu_choice is not None:

        current_datetime = datetime.now()

        selected_option = MENU_OPTIONS[menu_choice]
        formatted_time = current_datetime.strftime("%I:%M %p")
        formatted_date = (
            f"{current_datetime.strftime('%B')} "
            f"{current_datetime.day}, "
            f"{current_datetime.year}"
        )

        print(
            f"\nYou selected {menu_choice}. {selected_option} "
            f"at {formatted_time} on {formatted_date}."
        )

        if menu_choice == "1":
            getInput()

        elif menu_choice == "2":
            viewData(DATA_FILE)

        elif menu_choice == "3":
            generateReport(DATA_FILE)

        print()


if __name__ == "__main__":
    main()