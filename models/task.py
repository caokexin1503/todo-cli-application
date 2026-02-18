from datetime import datetime
from typing import Optional


class Task:
    def __init__(
        self,
        title: str,
        priority: int,
        due_date: str,
        completed: bool = False,
        task_id: Optional[int] = None
    ):
        self.task_id = task_id
        self.title = title
        self.priority = priority
        self.due_date = due_date
        self.completed = completed

    def __repr__(self) -> str:
        status = "✓" if self.completed else " "
        return (
            f"[{status}] "
            f"{self.title} | "
            f"Priority: {self.priority} | "
            f"Due: {self.due_date}"
        )

    def to_dict(self) -> dict:
        return {
            "task_id": self.task_id,
            "title": self.title,
            "priority": self.priority,
            "due_date": self.due_date,
            "completed": self.completed,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        return cls(
            task_id=data.get("task_id"),
            title=data["title"],
            priority=data["priority"],
            due_date=data["due_date"],
            completed=data.get("completed", False),
        )
