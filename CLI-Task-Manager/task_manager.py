
import argparse
import json
from pathlib import Path
from datetime import datetime

# JSON file to store tasks
TASKS_FILE = Path(__file__).with_name("tasks.json")


# Function 1: Load tasks
def load_tasks():
    if not TASKS_FILE.exists():
        return []

    try:
        with open(TASKS_FILE, "r") as file:
            data = json.load(file)

        return data if isinstance(data, list) else []

    except (json.JSONDecodeError, OSError):
        return []


# Function 2: Save tasks
def save_tasks(tasks):
    with open(TASKS_FILE, "w") as file:
        json.dump(tasks, file, indent=4)


# Function 3: Add a task
def add_task(title, due_date=None):
    tasks = load_tasks()

    task = {
        "id": max((t["id"] for t in tasks), default=0) + 1,
        "title": title,
        "status": "pending",
        "due_date": due_date
    }

    tasks.append(task)
    save_tasks(tasks)

    print(f"Task added successfully! ID: {task['id']}")


# Function 4: List tasks with filters
def list_tasks(status=None, due_date=None):
    tasks = load_tasks()

    if status:
        tasks = [t for t in tasks if t["status"] == status]

    if due_date:
        tasks = [t for t in tasks if t["due_date"] == due_date]

    if not tasks:
        print("No tasks found.")
        return

    print("\n--- TASK LIST ---")

    for task in tasks:
        print(
            f"ID: {task['id']} | "
            f"Title: {task['title']} | "
            f"Status: {task['status']} | "
            f"Due: {task['due_date'] or 'Not set'}"
        )


# Function 5: Mark task as completed
def complete_task(task_id):
    tasks = load_tasks()

    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "completed"
            save_tasks(tasks)
            print("Task marked as completed!")
            return

    print("Task not found.")


# Function 6: Delete a task
def delete_task(task_id):
    tasks = load_tasks()

    updated_tasks = [t for t in tasks if t["id"] != task_id]

    if len(updated_tasks) == len(tasks):
        print("Task not found.")
        return

    save_tasks(updated_tasks)
    print("Task deleted successfully!")


# Function 7: Validate date
def validate_date(date):
    if date is None:
        return

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        raise argparse.ArgumentTypeError(
            "Date must be in YYYY-MM-DD format."
        )

    return date


# Function 8: Main command-line program
def main():
    parser = argparse.ArgumentParser(
        description="A simple command-line task manager."
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Task title")
    add_parser.add_argument(
        "--due",
        type=validate_date,
        help="Due date (YYYY-MM-DD)"
    )

    # List command
    list_parser = subparsers.add_parser(
        "list",
        help="List tasks"
    )
    list_parser.add_argument(
        "--status",
        choices=["pending", "completed"],
        help="Filter by task status"
    )
    list_parser.add_argument(
        "--due-date",
        type=validate_date,
        help="Filter by exact due date (YYYY-MM-DD)"
    )

    # Complete command
    complete_parser = subparsers.add_parser(
        "complete",
        help="Mark a task as completed"
    )
    complete_parser.add_argument("id", type=int)

    # Delete command
    delete_parser = subparsers.add_parser(
        "delete",
        help="Delete a task"
    )
    delete_parser.add_argument("id", type=int)

    args = parser.parse_args()

    if args.command == "add":
        add_task(args.title, args.due)

    elif args.command == "list":
        list_tasks(args.status, args.due_date)

    elif args.command == "complete":
        complete_task(args.id)

    elif args.command == "delete":
        delete_task(args.id)


if __name__ == "__main__":
    main()
