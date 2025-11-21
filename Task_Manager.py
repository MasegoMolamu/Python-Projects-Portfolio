# -*- coding: utf-8 -*-
"""
Created on Sat Jun 7 22:19:47 2025

@author: Masego
"""

import tkinter as tk
from tkinter import messagebox

class Task:
    def __init__(self, title, description="No description provided"):
        self.title = title  # Task title
        self.description = description  # Task description
        self.is_completed = False  # Completion status

    def mark_complete(self):
        self.is_completed = True  # Mark task as complete

    def __str__(self):
        status = "✅ Completed" if self.is_completed else "❌ Not Completed"  # Status string
        return f"{self.title}: {self.description} - {status}"  # Task details string

class TaskManager:
    def __init__(self, root):
        self.tasks = []  # Task list
        self.root = root
        self.root.title("📋 Task Manager")  # Window title

        # Title Entry
        self.title_label = tk.Label(root, text="📝 Title:")
        self.title_label.pack()
        self.title_entry = tk.Entry(root)
        self.title_entry.pack()

        # Description Entry
        self.desc_label = tk.Label(root, text="🗒 Description:")
        self.desc_label.pack()
        self.desc_entry = tk.Entry(root)
        self.desc_entry.pack()

        # Buttons
        self.add_button = tk.Button(root, text="➕ Add Task", command=self.add_task)
        self.add_button.pack()

        self.complete_button = tk.Button(root, text="✅ Complete Task", command=self.complete_task)
        self.complete_button.pack()

        # Task Display
        self.task_listbox = tk.Listbox(root, width=50)
        self.task_listbox.pack()

        self.display_tasks()  # Initialize view

    def add_task(self):
        title = self.title_entry.get()  # Read task title
        description = self.desc_entry.get()  # Read task description
        if title:
            task = Task(title, description)  # Create new task
            self.tasks.append(task)  # Add to task list
            self.display_tasks()  # Refresh list
            self.title_entry.delete(0, tk.END)  # Clear title field
            self.desc_entry.delete(0, tk.END)  # Clear description field
        else:
            messagebox.showwarning("⚠️ Input Error", "Title cannot be empty!")  # Warn if title missing

    def complete_task(self):
        selected_index = self.task_listbox.curselection()  # Get selected task
        if selected_index:
            index = selected_index[0]
            self.tasks[index].mark_complete()  # Mark it complete
            self.display_tasks()  # Refresh display
        else:
            messagebox.showwarning("⚠️ Selection Error", "Select a task to mark as complete!")  # Warn if none

    def display_tasks(self):
        self.task_listbox.delete(0, tk.END)  # Clear list
        for task in self.tasks:
            self.task_listbox.insert(tk.END, str(task))  # Show task string

# Launch the app
if __name__ == "__main__":
    root = tk.Tk()
    app = TaskManager(root)
    root.mainloop()
