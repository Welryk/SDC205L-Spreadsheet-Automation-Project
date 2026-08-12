"""
data_entry.py

Contains functions used to collect temperature data
and perform Fahrenheit-to-Celsius conversions.
"""

from datetime import datetime


def convertData(data):
    """
    Accepts a temperature in Fahrenheit as a numeric argument
    and returns the converted temperature in Celsius.
    """

    return (data - 32) * 5 / 9


def getInput():
    """
    Collects temperature entries from the user and displays
    the original and converted values.
    """

    # Validate the number of entries being entered.
    while True:
        try:
            entry_count = int(input("\nHow many entries are you inputting? "))

            if entry_count <= 0:
                print("Please enter a number greater than 0.")
                continue

            break

        except ValueError:
            print("Please enter a whole number.")

    for entry in range(entry_count):

        print(f"\nEntry {entry + 1} of {entry_count}")

        # Require a date before continuing.
        while True:
            input_date = input("Enter a date: ").strip()

            if input_date:
                break

            print("Date cannot be blank.")

        # Validate the Fahrenheit temperature.
        while True:
            try:
                temperature_f = int(
                    input("Enter the highest temperature for the inputted date: ")
                )
                break

            except ValueError:
                print("Please enter the temperature as a whole number.")

        # convertData requires a numerical Fahrenheit value and returns the Celsius conversion.
        temperature_c = convertData(temperature_f)

        print(f"\nThe following was saved at {datetime.now()}:")
        print(f"{input_date}, {temperature_f}, {temperature_c:.2f}")