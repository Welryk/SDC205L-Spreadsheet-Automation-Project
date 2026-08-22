"""
data_entry.py

Contains functions used to collect temperature data,
perform Fahrenheit-to-Celsius conversions, and save
temperature records to the CSV file.
"""

from datetime import datetime

from file_operations import DATA_FILE, insertData


# Converts a Fahrenheit temperature to Celsius and returns the converted value.
def convertData(data):
    return (data - 32) * 5 / 9


# Collects temperature data from the user and stores each entry in ZooData.csv.
def getInput():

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

        while True:
            input_date = input("Enter a date: ").strip()

            if input_date:
                break

            print("Date cannot be blank.")

        while True:
            try:
                temperature_f = int(
                    input("Enter the highest temperature for the inputted date: ")
                )
                break

            except ValueError:
                print("Please enter the temperature as a whole number.")

        # convertData takes the Fahrenheit value and returns the Celsius conversion.
        temperature_c = convertData(temperature_f)

        data = f"{input_date},{temperature_f},{temperature_c:.2f}"

        if insertData(DATA_FILE, data):
            print(f"\nThe following data was saved at {datetime.now()}:")
            print(data)