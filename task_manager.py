from datetime import datetime
from typing import Optional

class Task:
    def __init__(self, title: str, priority: int = 1):
        self.title = title
        self.priority = priority
        self.completed = False
        self.created_at = datetime.now()
        
    def complete(self):
        self.completed = True

    def __repr__(self):
        status = "Done" if self.completed else "Pending"
        return f"[{status}] {self.title} (Priority: {self.priority})"
    
class TaskManager:
    def __init__(self):
        self.tasks: list[Task] = []

    def add_task(self, title: str, priority: int = 1):
        if not title.strip():
            raise ValueError("Task title cannot be empty")
        self.tasks.append(Task(title, priority))

    def remove_task(self, title: str):
        self.tasks = [task for task in self.tasks if task.title != title]