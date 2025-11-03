# load existing items
# 1. create a new item
# 2. list items
# 3. mark item as complete
# 4. save items

import json

file_name = 'todo_list.json'

def load_tasks():
    try:
        with open(file_name, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"tasks": []}

def save_tasks(tasks):
    try:
        with open(file_name, "w") as file:
            json.dump(tasks, file, indent=4)
    except IOError:
        print("Failed to save.")

    

def view_tasks(tasks):
    print("\n--- Your Tasks ---")
    if not tasks['tasks']:
        print("No tasks found.")
    else:
        for idx, task in enumerate(tasks['tasks']):
            status = "Done" if task['complete'] else "Not Done"
            print(f"{idx + 1}. {task['description']} [{status}]")
    print("------------------\n")
 
def create_task(tasks):
    description = input("Enter task description: ")
    if description:
        tasks["tasks"].append({"description": description, "complete": False})
        save_tasks(tasks)
        print("Task added.")
    else:
        print("Description cannot be empty.")

def mark_task_complete(tasks):
    view_tasks(tasks)
    if not tasks['tasks']:
        return

    try:
        task_num = int(input("Enter the task number to mark as complete: "))
        if 1 <= task_num <= len(tasks['tasks']):
            tasks['tasks'][task_num - 1]['complete'] = True
            save_tasks(tasks)
            print("Task marked as complete.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Invalid input. Please enter a number.")

def main():
    tasks = load_tasks()

    while True:
        print("\nTO-Do List Manager")
        print("1. View tasks")
        print("2. Add task")
        print("3. Completed Task")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            view_tasks(tasks)
        elif choice == '2':
            create_task(tasks)
        elif choice == '3':
            mark_task_complete(tasks)
        elif choice == '4':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

main()
