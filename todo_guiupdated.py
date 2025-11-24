import tkinter as tk
from tkinter import messagebox
import random

# Neon color palette
neon_colors = ["#ff4dff", "#ff99ff", "#cc66ff", "#aa00ff", "#ff66cc", "#d966ff"]

# ---------------------------
# FUNCTIONS
# ---------------------------

def animate_highlight(index, step=0):
    """Smooth fade animation when task is added or updated."""
    if step > 10:
        return
    
    fade_colors = ["#ffffff", "#f2e6ff", "#e6ccff", "#d9b3ff", "#cc99ff", "#bf80ff"]
    color = fade_colors[min(step, len(fade_colors)-1)]
    listbox.itemconfig(index, bg=color)
    
    root.after(40, lambda: animate_highlight(index, step + 1))


def on_enter_button(event):
    """Button hover effect"""
    event.widget.config(bg="#b366ff")


def on_leave_button(event):
    """Remove hover effect"""
    event.widget.config(bg=event.widget.default_color)


def add_task():
    task = entry.get()
    if task:
        listbox.insert(tk.END, task)
        
        # Neon random task color
        color = random.choice(neon_colors)
        listbox.itemconfig(tk.END, fg=color)

        # Highlight animation
        animate_highlight(listbox.size() - 1)

        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "You must type something!")


def delete_task():
    selected = listbox.curselection()
    if selected:
        listbox.delete(selected[0])
    else:
        messagebox.showwarning("Warning", "Select a task to delete")


def clear_tasks():
    if listbox.size() > 0:
        confirm = messagebox.askyesno("Confirm", "Clear all tasks?")
        if confirm:
            listbox.delete(0, tk.END)


def update_task():
    selected = listbox.curselection()
    new_text = entry.get()

    if not selected:
        messagebox.showwarning("Warning", "Select a task to update")
        return

    if not new_text:
        messagebox.showwarning("Warning", "Enter updated text")
        return
    
    index = selected[0]
    listbox.delete(index)
    listbox.insert(index, new_text)

    # New neon color
    listbox.itemconfig(index, fg=random.choice(neon_colors))

    # Highlight animation
    animate_highlight(index)

    entry.delete(0, tk.END)


# ---------------------------
# GUI SETUP
# ---------------------------

root = tk.Tk()
root.title("📝 Advanced To-Do List")
root.geometry("500x600")
root.configure(bg="#1a1a1a")

# Gradient background using canvas
canvas = tk.Canvas(root, width=500, height=600, highlightthickness=0)
canvas.place(x=0, y=0)

# Simple gradient simulation
for i in range(600):
    color = f"#1a1a1a{hex(255-i//3)[2:]}"
    canvas.create_line(0, i, 500, i, fill="#1a1a1a")

# Title with glow animation
title = tk.Label(root, text="✨ To-Do List ✨", font=("Arial Rounded MT Bold", 26),
                 bg="#1a1a1a", fg="#d6b3ff")
title.pack(pady=20)


def glow(step=0):
    colors = ["#d6b3ff", "#e0c2ff", "#ebd1ff", "#f5e0ff"]
    title.config(fg=colors[step % len(colors)])
    root.after(300, lambda: glow(step + 1))


glow()  # Start glow animation


# Entry box
entry = tk.Entry(root, font=("Arial", 16), width=25, bg="#d9b3ff", fg="black")
entry.pack(pady=10)

# Buttons
def create_button(text, command, color):
    btn = tk.Button(root, text=text, font=("Arial", 14, "bold"),
                    bg=color, fg="white", width=18, command=command,
                    relief=tk.FLAT, bd=0)
    btn.default_color = color

    # Bind hover animation
    btn.bind("<Enter>", on_enter_button)
    btn.bind("<Leave>", on_leave_button)

    return btn

add_btn = create_button("Add Task", add_task, "#9933ff")
update_btn = create_button("Update Task", update_task, "#6600cc")
delete_btn = create_button("Delete Task", delete_task, "#7a00cc")
clear_btn = create_button("Clear All", clear_tasks, "#550088")

add_btn.pack(pady=8)
update_btn.pack(pady=8)
delete_btn.pack(pady=8)
clear_btn.pack(pady=8)


# Listbox
listbox = tk.Listbox(root, font=("Arial", 16), width=40, height=12,
                     bg="#f2e6ff", fg="black",
                     selectbackground="#b366ff", highlightthickness=0)
listbox.pack(pady=20)

# Main loop
root.mainloop()
