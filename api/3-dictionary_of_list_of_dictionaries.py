
#!/usr/bin/python3
"""Export TODO lists for all employees to a JSON file."""

import json
import urllib.request


def get_employees():
    """Fetch all employees from the API."""
    url = "https://jsonplaceholder.typicode.com/users"
    with urllib.request.urlopen(url) as response:
        return json.loads(response.read().decode("utf-8"))


def get_all_tasks():
    """Fetch all TODO tasks from the API."""
    url = "https://jsonplaceholder.typicode.com/todos"
    with urllib.request.urlopen(url) as response:
        return json.loads(response.read().decode("utf-8"))


if __name__ == "__main__":
    employees = get_employees()
    tasks = get_all_tasks()

    all_tasks = {}

    for employee in employees:
        employee_id = str(employee.get("id"))
        username = employee.get("username")

        all_tasks[employee_id] = []

        for task in tasks:
            if task.get("userId") == employee.get("id"):
                all_tasks[employee_id].append({
                    "username": username,
                    "task": task.get("title"),
                    "completed": task.get("completed")
                })

    with open("todo_all_employees.json", "w") as json_file:
        json.dump(all_tasks, json_file)
