
# API

## Description

This project demonstrates how to use a REST API with Python.
It retrieves employee information and TODO tasks from the
JSONPlaceholder API and exports the information into different
data formats.

## Requirements

- Python 3
- urllib
- JSON
- CSV

## Tasks

### 0. Gather data from an API

File: `0-gather_data_from_an_API.py`

Displays an employee's completed tasks and total number of tasks.

Usage:

    python3 0-gather_data_from_an_API.py 2

### 1. Export to CSV

File: `1-export_to_CSV.py`

Exports all tasks belonging to an employee into a CSV file.

Usage:

    python3 1-export_to_CSV.py 2

Output: `2.csv`

### 2. Export to JSON

File: `2-export_to_JSON.py`

Exports an employee's tasks into a JSON file.

Usage:

    python3 2-export_to_JSON.py 2

Output: `2.json`

### 3. Dictionary of list of dictionaries

File: `3-dictionary_of_list_of_dictionaries.py`

Exports all employees and their TODO tasks into one JSON file.

Usage:

    python3 3-dictionary_of_list_of_dictionaries.py

Output: `todo_all_employees.json`

## API

The project uses JSONPlaceholder:

https://jsonplaceholder.typicode.com/

## Author

ALU Student
