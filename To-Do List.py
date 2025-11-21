# -*- coding: utf-8 -*-
"""
Created on Wed Jun  4 15:30:47 2025

@author: Masego
"""
import tkinter as tk
from tkinter import messagebox

def add_task():
    task = entry.get()  # Get task from entry box
    if task:
        listbox.insert(tk.END, f"📝 {task}")  # Add task to listbox
        entry.delete(0, tk.END)  # Clear entry box
    else:
        messagebox.showwarning("⚠️ Warning", "Please enter a task!")  # Show warning if entry is empty

def remove_task():
    try:
        listbox.delete(listbox.curselection())  # Delete selected task
    except:
        messagebox.showwarning("⚠️ Warning", "Please select a task!")  # Show warning if no task is selected

def mark_completed():
    try:
        task = listbox.get(listbox.curselection())  # Get selected task
        listbox.delete(tk.ACTIVE)  # Remove selected task
        listbox.insert(tk.END, f"✅ {task}")  # Mark task as completed
    except:
        messagebox.showwarning("⚠️ Warning", "Please select a task!")  # Show warning if no task is selected

root = tk.Tk()  # Create main window
root.title("🗂️ To-Do List")  # Set window title

entry = tk.Entry(root, width=30)  # Create entry field
entry.pack(pady=10)  # Pack entry with padding

tk.Button(root, text="➕ Add Task", command=add_task, width=15).pack(pady=5)  # Create Add button
tk.Button(root, text="❌ Remove Task", command=remove_task, width=15).pack(pady=5)  # Create Remove button
tk.Button(root, text="✔ Mark Completed", command=mark_completed, width=15).pack(pady=5)  # Create Complete button

listbox = tk.Listbox(root, width=40, height=12)  # Create listbox
listbox.pack(pady=10)  # Pack listbox with padding

root.mainloop()  # Run main event loop