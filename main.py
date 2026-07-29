"""
main.py

Week 1 Project
Spreadsheet Automation Menu
Richard Southwell
"""

from datetime import datetime

from menu import display_menu
from validation import get_menu_choice


def main():

    student_id = "ricsou2676"

    display_menu(student_id)

    menu_choice = get_menu_choice()

    print()
    print(f"\nYou selected option {menu_choice}.")
    print(f"\nCurrent date and time:\n{datetime.now().strftime('%B %d, %Y at %I:%M:%S %p')}")
    print()


if __name__ == "__main__":
    main()