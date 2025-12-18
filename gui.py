import tkinter as tk
from task_manager import TaskManager
class TaskTrackerGUI:
    """GUI application for managing tasks using Tkinter and TaskManager."""
    def __init__(self):
        """Initialize the task manager, main window, UI components, and start the GUI."""
        self.manager = TaskManager()
        self.root = tk.Tk()
        self.root.title("Task Tracker")
        self.build_ui()
        self.refresh_tasks()
        self.root.mainloop()
    def build_ui(self):
        """Create and arrange all UI widgets such as labels, entry fields, buttons, and listbox."""
        tk.Label(self.root, text="Task Title:").pack()
        frame = tk.Frame(self.root)
        frame.pack()
        self.entry = tk.Entry(frame, width=40)
        self.entry.pack(side=tk.LEFT)
        tk.Button(frame, text="Add", command=self.add_task).pack(side=tk.LEFT)
        self.listbox = tk.Listbox(self.root, width=60, height=15)
        self.listbox.pack()
        btn_frame = tk.Frame(self.root)
        btn_frame.pack()
        tk.Button(btn_frame, text="Mark Complete",
                  command=self.mark_complete).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Delete Task",
                  command=self.delete_task).pack(side=tk.LEFT, padx=5)
    def add_task(self):
        """Add a new task to the task manager using text from the entry field."""
        title = self.entry.get().strip()
        if title:
            self.manager.add_task(title)
            self.entry.delete(0, tk.END)
            self.refresh_tasks()
    def refresh_tasks(self):
        """Clear and reload the listbox with the current task list."""
        self.listbox.delete(0, tk.END)
        header = f"{'ID'.ljust(5)} {'Title'.ljust(30)} Status"
        self.listbox.insert(tk.END, header)
        self.listbox.insert(tk.END, "-" * 55)
        for t in self.manager.get_tasks():
            status = "Done" if t["completed"] else "Pending"
            line = f"{str(t['id']).ljust(5)} {t['title'].ljust(30)} {status}"
            self.listbox.insert(tk.END, line)
    def get_selected_id(self):
        """Return the ID of the selected task or None if no task is selected."""
        index = self.listbox.curselection()
        if not index or index[0] < 2:
            return None
        line = self.listbox.get(index)
        return int(line.split()[0])
    def mark_complete(self):
        """Mark the selected task as completed, if valid."""
        tid = self.get_selected_id()
        if tid:
            self.manager.complete_task(tid)
            self.refresh_tasks()
    def delete_task(self):
        """Delete the selected task from the task manager, if valid."""
        tid = self.get_selected_id()
        if tid:
            self.manager.delete_task(tid)
            self.refresh_tasks()
