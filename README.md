
# Personal Expense Tracker with CSV

## About the Project

Personal Expense Tracker is a Python-based project that helps users record and manage their daily expenses. It stores expense records in a CSV file so that the data remains saved even after closing the program.

## Features

- Add new expenses.
- View all recorded expenses.
- Filter expenses by category.
- Filter expenses by month.
- Calculate total spending for each category.
- Display the grand total.
- Find the biggest single expense.
- Save data permanently in a CSV file.
- Validate dates and amounts.

## Technologies Used

- Python
- CSV Module
- Datetime Module
- Dictionary
- File Handling

## Expense Categories

The program supports categories such as:

- Food
- Travel
- Study
- Bills
- Fun

Users can also enter other category names.

## Project Files

- main.py - Main Python program.
- expenses.csv - Stores expense records.
- README.md - Project documentation.

## How to Run

1. Install Python 3.10 or newer.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

   python main.py

## CSV Format

The expenses.csv file stores data in the following format:

date,category,description,amount

Example:

2026-10-01,Food,Lunch,120.00

## Main Menu

1. Add Expense
2. View All Expenses
3. Filter Expenses
4. Expense Summary
5. Quit
