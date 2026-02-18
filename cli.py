from services.task_service import TaskService


class TodoCLI:
    def __init__(self):
        self.service = TaskService()

    def run(self):
        while True:
            print("\n====== TODO LIST ======")
            print("1. Add Task")
            print("2. List Tasks")
            print("3. Complete Task")
            print("4. Delete Task")
            print("5. Exit")

            choice = input("Choose an option: ")

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.list_tasks()
            elif choice == "3":
                self.complete_task()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                print("Goodbye 👋")
                break
            else:
                print("Invalid choice. Try again.")

    def add_task(self):
        title = input("Title: ")
        priority = int(input("Priority (1-10): "))
        due_date = input("Due Date (YYYY-MM-DD): ")

        task = self.service.add_task(title, priority, due_date)
        print(f"Task added: {task}")

    def list_tasks(self):
        tasks = self.service.get_sorted_tasks()

        if not tasks:
            print("No tasks found.")
            return

        for task in tasks:
            print(f"{task.task_id}. {task}")

    def complete_task(self):
        task_id = int(input("Enter task ID to complete: "))
        success = self.service.complete_task(task_id)

        if success:
            print("Task marked as completed.")
        else:
            print("Task not found.")

    def delete_task(self):
        task_id = int(input("Enter task ID to delete: "))
        success = self.service.delete_task(task_id)

        if success:
            print("Task deleted.")
        else:
            print("Task not found.")
