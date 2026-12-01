import json


def read_file(file_path):
    """Show all tasks."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def read_file_by_status(file_path, task_filter):
    """Return all tasks with the requested status."""
    tasks = read_file(file_path)
    return [task for task in tasks if task["status"] == task_filter]


def write_file(file_path, new_task):
    """Update tasks."""
    tasks = read_file(file_path)

    tasks.append(new_task)

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=4)


def write_file_all(file_path, tasks):
    """Delete task"""
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=4)
