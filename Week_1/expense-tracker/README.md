# Expense Tracker

A small Python program that reads a CSV file of expenses and prints useful
totals in the terminal.

## How to run

    python main.py

## Menu

1. Show all expenses
2. Totals by category
3. Biggest expense
4. Quit
5. Totals by month (stretch goal)

## What it does

- Reads data/expenses.csv with csv.DictReader
- Converts the amount column to float so totals work
- Groups and totals spending by category
- Groups and totals spending by month (first 7 chars of the date)
- Finds the single biggest expense
- Prints results in aligned columns using f-strings

## Requirements

- Python 3.8+
- No third-party packages

## Sample output

    --- Expense Tracker ---
    1) Show all expenses
    2) Totals by category
    3) Biggest expense
    4) Quit
    5) Totals by month (stretch)
    Choose an option: 2

    Category            Total
    --------------------------
    Utilities          162.50
    Groceries          156.75
    Transport          100.70
    Entertainment       97.99
    Food                61.25
    --------------------------
    TOTAL              578.19