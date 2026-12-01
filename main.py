from file_service import read_file, read_file_by_status
from task_service import add, delete_task, list_all_tasks, update_task


def instructions():
    """Application manual"""
    print("----------- INSTRUCTIONS -----------")
    print("1. Add task")
    print("2. Update task")
    print("3. See all tasks")
    print("4. See tasks by status")
    print("5. Delete task")
    print("6. EXIT")
    print("------------------------------------")


instructions()
while True:
    command = input("Enter command: ").lower()
    if command == "1":
        add()
    elif command == "2":
        description = input("Task description: ").strip().lower()
        update_task(description)
    elif command == "3":
        list_all_tasks(read_file("tasks.json"))
    elif command == "4":
        task_filter = input("Filter status by: ").strip().lower()
        print(read_file_by_status("tasks.json", task_filter))
    elif command == "5":
        prefix = input("Task ID: ").strip().lower()
        delete_task(prefix)
    if command == "exit":
        print("Exiting...")
        break
