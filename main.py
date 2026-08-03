"""
main.py

Week 2 Project
Application Flow Control
Spreadsheet Automation Menu
Richard Southwell
"""

from datetime import datetime

from menu import MENU_OPTIONS, display_menu
from validation import get_menu_choice


def main():

    student_id = "ricsou2676"

    display_menu(student_id)

    menu_choice = get_menu_choice(MENU_OPTIONS)

    if menu_choice is not None:
        current_datetime = datetime.now()

        selected_option = MENU_OPTIONS[menu_choice]
        formatted_time = current_datetime.strftime("%I:%M %p")
        formatted_date = current_datetime.strftime("%B %d, %Y")

        print(
            f"\nYou selected {menu_choice}. {selected_option} "
            f"at {formatted_time} on {formatted_date}."
        )
        print()


if __name__ == "__main__":
    main()