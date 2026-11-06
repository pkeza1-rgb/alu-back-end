
#!/usr/bin/python3
"""Gather and display an employee's TODO list progress."""

import json
import sys
import urllib.request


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

    employee_name = employee.get("name")
    completed_tasks = [
        task for task in tasks if task.get("completed") is True
    ]

    print("Employee {} is done with tasks({}/{}):".format(
        employee_name, len(completed_tasks), len(tasks)
    ))

    for task in completed_tasks:
        print("\t {}".format(task.get("title")))
