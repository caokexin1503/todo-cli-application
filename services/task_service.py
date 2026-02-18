from typing import List
from datetime import datetime
from models.task import Task
from storage.task_repository import TaskRepository


class TaskService:
    def __init__(self):
        self.repository = TaskRepository()

    def add_task(self, title: str, priority: int, due_date: str) -> Task:
        tasks = self.repository.load_tasks()

        new_id = self.repository.get_next_id()
        new_task = Task(
            task_id=new_id,
            title=title,
            priority=priority,
            due_date=due_date,
            completed=False
        )

        tasks.append(new_task)
        self.repository.save_tasks(tasks)

        return new_task

    def delete_task(self, task_id: int) -> bool:
        tasks = self.repository.load_tasks()
        filtered_tasks = [task for task in tasks if task.task_id != task_id]

        if len(filtered_tasks) == len(tasks):
            return False

        self.repository.save_tasks(filtered_tasks)
        return True

    def complete_task(self, task_id: int) -> bool:
        tasks = self.repository.load_tasks()

        for task in tasks:
            if task.task_id == task_id:
                task.completed = True
                self.repository.save_tasks(tasks)
                return True

        return False

    def get_sorted_tasks(self) -> List[Task]:
        tasks = self.repository.load_tasks()

        def calculate_score(task: Task) -> float:
            days_left = self._days_until_due(task.due_date)

            priority_weight = 2
            urgency_weight = 1

            score = (task.priority * priority_weight) - (days_left * urgency_weight)
            return score

        return sorted(tasks, key=calculate_score, reverse=True)

    def _days_until_due(self, due_date: str) -> int:
        due = datetime.strptime(due_date, "%Y-%m-%d")
        today = datetime.today()
        delta = due - today
        return delta.days
