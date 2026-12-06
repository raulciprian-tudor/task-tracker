from file_service import read_file
from task_service import (
    add,
    delete_task,
    list_all_tasks,
    list_tasks_by_status,
    update_task_description,
    update_task_status,
)


def instructions():
    """Application manual"""
    print("----------- INSTRUCTIONS -----------")
    print("1. Add task")
    print("2. Update task description")
    print("3. Update task status")
    print("4. See all tasks")
    print("5. See tasks by status")
    print("6. Delete task")
    print("7. EXIT")
    print("------------------------------------")


instructions()
while True:
    command = input("Enter command: ").lower()
    if command == "1":
        add()
    elif command == "2":
        description = input("Task description: ").strip().lower()
        update_task_description(description)
    elif command == "3":
        description = input("Task description: ").strip().lower()
        update_task_status(description)
    elif command == "4":
        list_all_tasks(read_file("tasks.json"))
    elif command == "5":
        list_tasks_by_status()
    elif command == "6":
        prefix = input("Task ID: ").strip().lower()
        delete_task(prefix)
    if command == "exit":
        print("Exiting...")
        break
