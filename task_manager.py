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