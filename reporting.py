"""
reporting.py

Contains functions used to generate Excel reports
and charts from the saved CSV temperature data.
"""

import csv
from datetime import datetime
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference


# Defines the project folder and final Excel report location.
PROJECT_DIRECTORY = Path(__file__).resolve().parent
REPORT_FILE = PROJECT_DIRECTORY / "final.xlsx"


# Creates an Excel spreadsheet and chart from the CSV data.
# Requires the CSV file path and chart type as arguments and returns no value.
def createChart(path, chart_type):

    while True:
        print("\nChoose the temperature data to graph:")
        print("1. Fahrenheit")
        print("2. Celsius")

        data_choice = input("\nEnter your selection (1-2): ")

        if data_choice in ("1", "2"):
            break

        print("\nError: Please enter 1 or 2.")

    dates = []
    fahrenheit_values = []
    celsius_values = []

    try:
        with open(path, "r", encoding="utf-8", newline="") as file:
            reader = csv.reader(file)

            for row in reader:
                if len(row) >= 3:
                    dates.append(row[0])
                    fahrenheit_values.append(float(row[1]))
                    celsius_values.append(float(row[2]))

    except FileNotFoundError:
        print("\nError: No data file has been created yet.")
        return

    except ValueError as error:
        print(f"\nError reading data: {error}")
        return

    except OSError as error:
        print(f"\nError reading file: {error}")
        return

    if not dates:
        print("\nError: No data is available to graph.")
        return

    workbook = Workbook()
    worksheet = workbook.active
    worksheet.title = "Temperature Data"

    worksheet.append(["Date", "Fahrenheit", "Celsius"])

    for index in range(len(dates)):
        worksheet.append(
            [
                dates[index],
                fahrenheit_values[index],
                celsius_values[index],
            ]
        )

    # Make the visible worksheet easier to read.
    worksheet.column_dimensions["A"].width = 15
    worksheet.column_dimensions["B"].width = 15
    worksheet.column_dimensions["C"].width = 15

    if data_choice == "1":
        data_column = 2
        data_label = "Fahrenheit"
        y_axis_title = "Temperature (°F)"
    else:
        data_column = 3
        data_label = "Celsius"
        y_axis_title = "Temperature (°C)"

    if chart_type == "bar":
        chart = BarChart()
    else:
        chart = LineChart()

    # Use only the selected temperature column as the chart data.
    values = Reference(
        worksheet,
        min_col=data_column,
        min_row=1,
        max_row=worksheet.max_row,
    )

    # Use column A as the X-axis labels.
    categories = Reference(
        worksheet,
        min_col=1,
        min_row=2,
        max_row=worksheet.max_row,
    )

    chart.add_data(values, titles_from_data=True)
    chart.set_categories(categories)

    chart.title = (
        f"ricsou2676 Temperature Report - "
        f"{datetime.now().strftime('%m/%d/%Y')}"
    )

    chart.x_axis.title = "Date"
    chart.y_axis.title = y_axis_title

    # Force Excel to display every date label on the category axis.
    chart.x_axis.delete = False
    chart.x_axis.tickLblPos = "low"
    chart.x_axis.tickMarkSkip = 1

    chart.legend = None

    chart.height = 10
    chart.width = 18

    worksheet.add_chart(chart, "E2")

    workbook.save(REPORT_FILE)

    print(
        f"\n{data_label} {chart_type} chart created successfully."
        f"\nReport saved to: {REPORT_FILE}"
    )


# Prompts the user to select a graph type and calls createChart.
# Requires the CSV file path as an argument and returns no value.
def generateReport(path):

    while True:
        print("\nChoose a chart type:")
        print("1. Bar Chart")
        print("2. Line Chart")

        chart_choice = input("\nEnter your selection (1-2): ")

        if chart_choice == "1":
            createChart(path, "bar")
            break

        if chart_choice == "2":
            createChart(path, "line")
            break

        print("\nError: Please enter 1 or 2.")