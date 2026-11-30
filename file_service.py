import json


def read_file(file_path):
    """Show all tasks."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def read_file_by_status(file_path, task_filter):
    """Show all tasks by status."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            tasks = json.load(f)
            for task in tasks:
                # TODO - filter tasks by status and output it
                if task["status"] == task_filter:
                    return task
    except FileNotFoundError:
        return []


def write_file(file_path, new_task):
    """Update the tasks."""
    tasks = read_file(file_path)

    tasks.append(new_task)

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=4)
