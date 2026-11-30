from file_service import read_file, read_file_by_status
from task_service import add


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
    elif command == "3":
        print(read_file("tasks.json"))
    elif command == "4":
        task_filter = input("Filter status by: ")
        read_file_by_status("tasks.json", task_filter)
    elif command == "5":
        print("Delete Task - Work in progress")
    if command == "exit":
        print("Exiting...")
        break
