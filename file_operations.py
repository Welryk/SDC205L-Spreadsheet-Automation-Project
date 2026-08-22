"""
file_operations.py

Contains functions used to write data to and read data from the CSV file.
"""

from pathlib import Path


# Defines the project folder and the CSV file location.
PROJECT_DIRECTORY = Path(__file__).resolve().parent
DATA_FILE = PROJECT_DIRECTORY / "ZooData.csv"


# Appends a comma-separated data string to the specified CSV file.
def insertData(path, data):
    try:
        with open(path, "a", encoding="utf-8") as file:
            file.write(data + "\n")

        return True

    except OSError as error:
        print(f"\nError writing to file: {error}")
        return False


# Displays the path and contents of the specified CSV file.
def viewData(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            print(f"\nFile: {path}\n")

            contents = file.read()

            if contents:
                print(contents, end="")
            else:
                print("No data has been saved yet.")

    except FileNotFoundError:
        print("\nError: No data file has been created yet.")

    except OSError as error:
        print(f"\nError reading file: {error}")