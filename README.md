# SDC205L Spreadsheet Automation Project

Python for Data Analytics Lab semester project for ECPI University.

## Course

SDC205L – Python for Data Analytics Lab

## Student

Richard Southwell
Student ID: ricsou2676

## Project Overview

This repository contains the development of a spreadsheet automation application created throughout the SDC205L course. The project is expanded each week as new Python concepts, control structures, data-handling techniques, file operations, and reporting features are introduced.

The completed application will allow users to:

* Input data
* View current data
* Generate reports

## Current Features

* Boxed application menu
* Menu options stored in a Python dictionary
* Menu options displayed using a `for` loop
* User selection validation against the available menu options
* Error feedback for invalid menu selections
* Descriptive feedback showing the selected option number and name
* Formatted current time and date display
* Temperature data input
* Fahrenheit-to-Celsius conversion
* Multiple data entries using a `for` loop
* Functions using arguments and return values
* CSV file creation and append operations
* Temperature records stored in `ZooData.csv`
* CSV file reading and display
* File error handling using `try-except`
* Separate file-operation functions for reading and writing data
* Modular Python file structure

## Project Files

* `main.py` – Runs the application and routes menu selections to the appropriate functionality
* `menu.py` – Stores and displays the application menu
* `validation.py` – Validates the user’s menu selection
* `data_entry.py` – Collects temperature data, converts Fahrenheit to Celsius, and sends records to the CSV file
* `file_operations.py` – Contains functions for writing to and reading from the CSV file
* `ZooData.csv` – Stores the entered date, Fahrenheit temperature, and converted Celsius temperature
* `.gitignore` – Prevents generated Python cache files from being tracked
* `README.md` – Documents the project, features, and development progress

## Development Status

### Week 1

* Created the initial spreadsheet automation menu.
* Added a boxed layout for improved readability.
* Added menu selection validation.
* Added formatted date and time output.
* Organized the application into separate Python modules.

### Week 2

* Stored the menu options in a Python dictionary.
* Used a `for` loop to display the menu options.
* Validated user input against the available dictionary keys.
* Added error handling for invalid menu selections.
* Added descriptive output showing the selected option number and option name.
* Updated the output to display the selected option, time, and date in a user-friendly sentence.

### Week 3

* Added functionality to the Input Data menu option.
* Added a function to collect multiple temperature entries from the user.
* Used a `for` loop to process the requested number of entries.
* Added date input for each temperature entry.
* Added a conversion function that accepts Fahrenheit as an argument and returns Celsius.
* Added Fahrenheit-to-Celsius calculations using the required conversion formula.
* Added output showing the entered date, Fahrenheit temperature, converted Celsius temperature, and timestamp.
* Continued using functions to keep the application modular and organized.

### Week 4

* Added CSV file creation and storage.
* Added an `insertData()` function that appends temperature records to `ZooData.csv`.
* Added a `viewData()` function that reads and displays the saved CSV data.
* Connected menu option 2 to the View Current Data functionality.
* Added file error handling using `try-except` statements.
* Added handling for missing CSV files.
* Added success feedback when data is written to the CSV file.
* Continued storing the date, Fahrenheit temperature, and Celsius conversion for each entry.
* Added a separate `file_operations.py` module for file-related functionality.
* Added comments above functions describing their purpose.

## Planned Development

Future project updates will add:

* Excel spreadsheet generation
* Bar and line chart creation
* Generate Report functionality
* Final report generation