import time
from datetime import datetime
from storage import load_tasks


def start_reminder_service():
    print("\n🔔 Reminder service started (Ctrl+C to stop)\n")

    triggered = set()

    try:
        while True:
            now = datetime.now()

            tasks = load_tasks()
            for task in tasks:
                if task["completed"]:
                    continue
                if not task["reminder"]:
                    continue

                reminder_time = datetime.strptime(
                    task["reminder"], "%Y-%m-%d %H:%M"
                )

                if now >= reminder_time and task["id"] not in triggered:
                    print(f"⏰ REMINDER: {task['title']}")
                    triggered.add(task["id"])

            time.sleep(30)

    except KeyboardInterrupt:
        print("\nReminder service stopped.")
