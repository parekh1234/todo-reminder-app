from todo import add_task, list_tasks, complete_task, delete_task
from reminder import start_reminder_service


def menu():
    print("\n--- TO-DO APP ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Start Reminder Service")
    print("6. Exit")


while True:
    menu()
    choice = input("Choose an option: ")

    if choice == "1":
        title = input("Task title: ")
        reminder = input("Reminder (YYYY-MM-DD HH:MM) or leave blank: ")
        reminder = reminder if reminder else None
        add_task(title, reminder)
        print("Task added.")

    elif choice == "2":
        tasks = list_tasks()
        for task in tasks:
            status = "✓" if task["completed"] else " "
            print(f"[{status}] {task['id']}. {task['title']} (Reminder: {task['reminder']})")

    elif choice == "3":
        task_id = int(input("Task ID to complete: "))
        complete_task(task_id)
        print("Task marked as completed.")

    elif choice == "4":
        task_id = int(input("Task ID to delete: "))
        delete_task(task_id)
        print("Task deleted.")

    elif choice == "5":
        start_reminder_service()

    elif choice == "6":
        break

    else:
        print("Invalid choice.")
