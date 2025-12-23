from datetime import datetime
from storage import load_tasks, save_tasks


def add_task(title, reminder_time):
    tasks = load_tasks()
    task_id = len(tasks) + 1

    task = {
        "id": task_id,
        "title": title,
        "completed": False,
        "reminder": reminder_time
    }

    tasks.append(task)
    save_tasks(tasks)


def list_tasks():
    tasks = load_tasks()
    return tasks


def complete_task(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            break
    save_tasks(tasks)


def delete_task(task_id):
    tasks = load_tasks()
    tasks = [task for task in tasks if task["id"] != task_id]
    save_tasks(tasks)
