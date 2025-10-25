import tkinter as tk
from tkinter import messagebox
import os

TODO_FILE = "todo_list.txt"

def load_tasks():
    """Load tasks from file."""
    tasks = []
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, "r") as f:
            for line in f:
                task, done = line.strip().rsplit(" | ", 1)
                tasks.append({"task": task, "done": done == "True"})
    return tasks

def save_tasks(tasks):
    """Save tasks to file."""
    with open(TODO_FILE, "w") as f:
        for t in tasks:
            f.write(f"{t['task']} | {t['done']}\n")

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📝 To-Do List App")
        self.root.geometry("400x500")
        self.root.config(bg="#f0f0f0")

        self.tasks = load_tasks()

        # --- Title ---
        tk.Label(root, text="My To-Do List", font=("Arial", 18, "bold"), bg="#f0f0f0").pack(pady=10)

        # --- Entry Frame ---
        entry_frame = tk.Frame(root, bg="#f0f0f0")
        entry_frame.pack(pady=10)

        self.task_entry = tk.Entry(entry_frame, width=25, font=("Arial", 14))
        self.task_entry.pack(side=tk.LEFT, padx=5)
        tk.Button(entry_frame, text="Add", font=("Arial", 12), command=self.add_task, bg="#4CAF50", fg="white").pack(side=tk.LEFT)

        # --- Task List ---
        self.listbox = tk.Listbox(root, width=45, height=15, selectmode=tk.SINGLE, font=("Arial", 12))
        self.listbox.pack(pady=10)
        self.refresh_tasks()

        # --- Buttons ---
        btn_frame = tk.Frame(root, bg="#f0f0f0")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Mark as Done", command=self.mark_done, bg="#2196F3", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Delete", command=self.delete_task, bg="#f44336", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Save", command=self.save_and_exit, bg="#9C27B0", fg="white").pack(side=tk.LEFT, padx=5)

    def add_task(self):
        task_text = self.task_entry.get().strip()
        if not task_text:
            messagebox.showwarning("Warning", "Task cannot be empty!")
            return
        self.tasks.append({"task": task_text, "done": False})
        self.task_entry.delete(0, tk.END)
        self.refresh_tasks()

    def mark_done(self):
        try:
            index = self.listbox.curselection()[0]
            self.tasks[index]["done"] = True
            self.refresh_tasks()
        except IndexError:
            messagebox.showinfo("Info", "Select a task to mark as done.")

    def delete_task(self):
        try:
            index = self.listbox.curselection()[0]
            del self.tasks[index]
            self.refresh_tasks()
        except IndexError:
            messagebox.showinfo("Info", "Select a task to delete.")

    def refresh_tasks(self):
        self.listbox.delete(0, tk.END)
        for t in self.tasks:
            text = t["task"] + (" ✔️" if t["done"] else "")
            self.listbox.insert(tk.END, text)

    def save_and_exit(self):
        save_tasks(self.tasks)
        messagebox.showinfo("Saved", "Tasks saved successfully!")
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()
