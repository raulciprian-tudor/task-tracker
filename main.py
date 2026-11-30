import json
import uuid
from datetime import UTC, datetime


def instructions():
    """Application manual"""
    print("----------- INSTRUCTIONS -----------")
    print("1. ADD --> Add task")
    print("2. UPDATE --> Update task")
    print("3. LIST --> See all tasks")
    print("4. FILTER --> See tasks by status")
    print("5. DELETE --> Delete task")
    print("6. EXIT --> Exit program")
    print("------------------------------------")


data = {}


def read_file(file_path):
    """Open the json file and output the data if it exists."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


def write_file(file_path, new_task):
    """Update the json file."""
    tasks = read_file(file_path)

    tasks[new_task["id"]] = new_task

    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=4)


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


instructions()
while True:
    command = input("Enter command: ").lower()
    if command == "add":
        add()
    if command == "list":
        print(read_file("tasks.json"))
    if command == "exit":
        print("Exiting...")
        break
