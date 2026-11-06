
#!/usr/bin/python3
"""Export an employee's TODO list to a CSV file."""

import csv
import sys
import urllib.request
import json


def get_employee(employee_id):
    """Fetch employee information from the API."""
    url = "https://jsonplaceholder.typicode.com/users/{}".format(
        employee_id
    )
    with urllib.request.urlopen(url) as response:
        return json.loads(response.read().decode("utf-8"))


def get_tasks(employee_id):
    """Fetch all TODO tasks belonging to an employee."""
    url = "https://jsonplaceholder.typicode.com/todos?userId={}".format(
        employee_id
    )
    with urllib.request.urlopen(url) as response:
        return json.loads(response.read().decode("utf-8"))


if __name__ == "__main__":
    employee_id = int(sys.argv[1])

    employee = get_employee(employee_id)
    tasks = get_tasks(employee_id)

    username = employee.get("username")

    with open("{}.csv".format(employee_id), "w") as csv_file:
        writer = csv.writer(csv_file, quoting=csv.QUOTE_ALL)

        for task in tasks:
            writer.writerow([
                employee_id,
                username,
                task.get("completed"),
                task.get("title")
            ])
