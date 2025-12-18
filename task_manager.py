"""Manages tasks: add, complete, delete, and persist them in a JSON file."""
import json
import os
class TaskManager:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = []
        self.load()
    def load(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as f:
                    self.tasks = json.load(f)
            except:
                self.tasks = []
        for t in self.tasks:
            if "completed" not in t:
                t["completed"] = False
    def save(self):
        with open(self.filename, "w") as f:
            json.dump(self.tasks, f, indent=2)
    def get_next_id(self):
        if not self.tasks:
            return 1
        return max(t["id"] for t in self.tasks) + 1
    def add_task(self, title):
        new_task = {
            "id": self.get_next_id(),
            "title": title,
            "completed": False
        }
        self.tasks.append(new_task)
        self.save()
    def complete_task(self, task_id):
        for t in self.tasks:
            if t["id"] == task_id:
                t["completed"] = True
                self.save()
                break
    def delete_task(self, task_id):
        self.tasks = [t for t in self.tasks if t["id"] != task_id]
        self.save()
    def get_tasks(self):
        return self.tasks