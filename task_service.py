import uuid
from datetime import UTC, datetime

from file_service import read_file, write_file, write_file_all


def add():
    """Given description from user, create a new task and add it to json"""
    description = input("Description: ").lower().capitalize()
    task_id = str(uuid.uuid4())
    now = datetime.now(UTC).isoformat()

    write_file(
        "tasks.json",
        {
            "id": task_id,
            "description": description,
            "status": "open",
            "createdAt": now,
            "updatedAt": now,
        },
    )


def update_task(description):
    """Update task description"""
    tasks = read_file("tasks.json")

    print(f"tasks: {tasks}")

    matches = [
        task
        for task in tasks
        if description and task["description"].lower() == description
    ]

    print(f"matches: {matches}")

    if len(matches) == 1:
        new_description = input("New description: ").strip().lower()
        if len(new_description) > 1:
            for task in tasks:
                if task["description"] == matches[0]["description"]:
                    task["description"] = new_description

            write_file_all("tasks.json", tasks)
            print(f"tasks: {tasks}")
        else:
            print("Please provide a valid description.")
            new_description = input("New description: ").strip().lower()
    elif len(matches) > 1:
        print(f"Tasks matched: {matches}")
    else:
        print("No tasks matched.")


def delete_task(prefix):
    """Delete task by ID"""
    tasks = read_file("tasks.json")

    matches = [task for task in tasks if prefix and task["id"].startswith(prefix)]
    if len(matches) == 1:
        tasks.remove(matches[0])
        write_file_all("tasks.json", tasks)
    elif len(matches) > 1:
        print(f"Tasks matched: {matches}")
    else:
        print("No tasks matched.")


def mark_task_as_done():
    """Mark task as done"""


def mark_in_progress():
    """Mark task in progress"""


def list_all_tasks(tasks):
    """Show all tasks"""
    if not tasks:
        print("No tasks to show.")
        return

    status_width = max(len("Status"), max(len(task["status"]) for task in tasks))

    print(f"{'ID':<8}  {'Status':<{status_width}}  Description")
    for task in tasks:
        short_id = task["id"][:8]
        print(f"{short_id:<8}  {task['status']:<{status_width}}  {task['description']}")


def list_tasks_done():
    """Show all tasks in done"""


def list_tasks_not_done():
    """Show all tasks in not-done"""


def list_tasks_in_progress():
    """Show all tasks in progress"""
