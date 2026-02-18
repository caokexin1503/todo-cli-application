import json
import os
from typing import List
from models.task import Task


class TaskRepository:
    def __init__(self, file_path: str = "storage/tasks.json"):
        self.file_path = file_path
        self._ensure_file_exists()

    def _ensure_file_exists(self):
        """If JSON file does not exist, create an empty one."""
        if not os.path.exists(self.file_path):
            with open(self.file_path, "w") as f:
                json.dump([], f)

    def load_tasks(self) -> List[Task]:
        """Load all tasks from JSON file."""
        with open(self.file_path, "r") as f:
            data = json.load(f)
            return [Task.from_dict(item) for item in data]

    def save_tasks(self, tasks: List[Task]):
        """Save all tasks to JSON file."""
        with open(self.file_path, "w") as f:
            json.dump([task.to_dict() for task in tasks], f, indent=4)

    def get_next_id(self) -> int:
        tasks = self.load_tasks()

        if not tasks:
            return 1

        return max(task.task_id or 0 for task in tasks) + 1
