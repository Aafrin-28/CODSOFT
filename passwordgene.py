import tkinter as tk
from tkinter import messagebox
import random
import string

# ---------------------------
# PASSWORD GENERATION FUNCTION
# ---------------------------

def generate_password():
    length = length_entry.get()

    if not length.isdigit() or int(length) < 4:
        messagebox.showwarning("Invalid Input", "Enter a valid number (minimum 4).")
        return

    length = int(length)

    characters = string.ascii_lowercase  # basic

    if upper_var.get():
        characters += string.ascii_uppercase
    if num_var.get():
        characters += string.digits
    if sym_var.get():
        characters += "!@#$%^&*()_+-=[]{}|;:,.<>?/"

    if not characters:
        messagebox.showwarning("Error", "Select at least one character type!")
        return

    password = "".join(random.choice(characters) for _ in range(length))

    password_label.config(text=password)
    highlight_password()
    

# ---------------------------
# COPY TO CLIPBOARD
# ---------------------------

def copy_password():
    pwd = password_label.cget("text")
    if pwd.strip() != "":
        root.clipboard_clear()
        root.clipboard_append(pwd)
        messagebox.showinfo("Copied", "Password copied to clipboard!")
    else:
        messagebox.showwarning("Error", "Generate a password first!")


# ---------------------------
# ANIMATION EFFECTS
# ---------------------------

def highlight_password(step=0):
    colors = ["#ffccf2", "#ffb3e6", "#ff99dd", "#ff80d4", "#ff66cc", "#ff4dc4"]
    if step >= len(colors):
        password_label.config(bg="#ffe6f7")
        return

    password_label.config(bg=colors[step])
    root.after(80, lambda: highlight_password(step + 1))


def on_enter_button(event):
    event.widget.config(bg="#ff4dc4")


def on_leave_button(event):
    event.widget.config(bg=event.widget.default_color)


# ---------------------------
# GUI SETUP
# ---------------------------

root = tk.Tk()
root.title("💗 Pink Password Generator 💗")
root.geometry("480x550")
root.configure(bg="#ffccf2")

# Title
title = tk.Label(root, text="💗 Password Generator 💗", font=("Arial Rounded MT Bold", 24),
                 bg="#ffccf2", fg="#cc0099")
title.pack(pady=20)


# Password Length Input
length_frame = tk.Frame(root, bg="#ffccf2")
length_frame.pack(pady=10)

tk.Label(length_frame, text="Password Length:", font=("Arial", 16),
         bg="#ffccf2", fg="#cc0099").grid(row=0, column=0, padx=5)

length_entry = tk.Entry(length_frame, font=("Arial", 16), width=6, bg="#ffe6f7")
length_entry.grid(row=0, column=1)


# Complexity Checkboxes
options_frame = tk.Frame(root, bg="#ffccf2")
options_frame.pack(pady=10)

upper_var = tk.BooleanVar()
num_var = tk.BooleanVar()
sym_var = tk.BooleanVar()

tk.Checkbutton(options_frame, text="Include Uppercase Letters", variable=upper_var,
               font=("Arial", 14), bg="#ffccf2", fg="#b30086",
               activebackground="#ffccf2", activeforeground="#b30086").pack(anchor="w")

tk.Checkbutton(options_frame, text="Include Numbers", variable=num_var,
               font=("Arial", 14), bg="#ffccf2", fg="#b30086",
               activebackground="#ffccf2", activeforeground="#b30086").pack(anchor="w")

tk.Checkbutton(options_frame, text="Include Symbols", variable=sym_var,
               font=("Arial", 14), bg="#ffccf2", fg="#b30086",
               activebackground="#ffccf2", activeforeground="#b30086").pack(anchor="w")


# Buttons
def create_button(text, command, color):
    btn = tk.Button(root, text=text, font=("Arial", 16, "bold"),
                    bg=color, fg="white", width=20,
                    command=command, relief=tk.FLAT, bd=0)
    btn.default_color = color
    btn.bind("<Enter>", on_enter_button)
    btn.bind("<Leave>", on_leave_button)
    return btn


gen_button = create_button("Generate Password 💗", generate_password, "#ff66cc")
copy_button = create_button("Copy to Clipboard 📋", copy_password, "#ff4db8")

gen_button.pack(pady=10)
copy_button.pack(pady=10)


# Display Area
password_label = tk.Label(root, text="", font=("Arial", 18, "bold"),
                         bg="#ffe6f7", fg="#99004d", width=30, height=2)
password_label.pack(pady=30)


# Run the App
root.mainloop()
