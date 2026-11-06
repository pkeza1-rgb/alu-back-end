
#!/usr/bin/python3
"""Export an employee's TODO list to a JSON file."""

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

    username = employee.get("username")

    employee_tasks = []

    for task in tasks:
        employee_tasks.append({
            "task": task.get("title"),
            "completed": task.get("completed"),
            "username": username
        })

    data = {str(employee_id): employee_tasks}

    with open("{}.json".format(employee_id), "w") as json_file:
        json.dump(data, json_file)
