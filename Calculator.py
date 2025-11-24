import tkinter as tk

# ---------------------------
# FUNCTIONS
# ---------------------------

def click_btn(value):
    entry.insert(tk.END, value)

def clear_entry():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")


# ---------------------------
# MAIN WINDOW
# ---------------------------

root = tk.Tk()
root.title("Green Calculator")
root.geometry("300x450")
root.resizable(False, False)

# Calculator body background
root.configure(bg="#cfe9cf")  # soft greenish-gray background


# ---------------------------
# DISPLAY (REALISTIC GREEN LCD)
# ---------------------------

entry = tk.Entry(root, font=("Digital-7", 30),
                 bd=8, relief=tk.SUNKEN,
                 bg="#dfffd9", fg="#003300",
                 justify="right")
entry.pack(fill="x", padx=10, pady=20)


# ---------------------------
# BUTTON AREA
# ---------------------------

frame = tk.Frame(root, bg="#cfe9cf")
frame.pack()

# Greenish color palette
num_color = "#e9ffe9"          # very light green for numbers
op_color = "#99d98c"           # soft green for operators
equal_color = "#52b788"        # greenish-blue equals button
clear_color = "#d9534f"        # red for clear button


# Button generator
def create_button(text, row, col, color, command):
    btn = tk.Button(frame, text=text, font=("Arial", 16, "bold"),
                    bg=color, fg="black", width=4, height=1,
                    relief=tk.RAISED, bd=3,
                    command=command)
    btn.grid(row=row, column=col, padx=5, pady=5)


# ---------------------------
# BUTTON LAYOUT (REALISTIC SMALL BUTTONS)
# ---------------------------

# Row 0
create_button("C", 0, 0, clear_color, clear_entry)
create_button("/", 0, 1, op_color, lambda: click_btn("/"))
create_button("*", 0, 2, op_color, lambda: click_btn("*"))
create_button("-", 0, 3, op_color, lambda: click_btn("-"))

# Row 1
create_button("7", 1, 0, num_color, lambda: click_btn("7"))
create_button("8", 1, 1, num_color, lambda: click_btn("8"))
create_button("9", 1, 2, num_color, lambda: click_btn("9"))
create_button("+", 1, 3, op_color, lambda: click_btn("+"))

# Row 2
create_button("4", 2, 0, num_color, lambda: click_btn("4"))
create_button("5", 2, 1, num_color, lambda: click_btn("5"))
create_button("6", 2, 2, num_color, lambda: click_btn("6"))

# Tall "=" button
btn_equal = tk.Button(frame, text="=", font=("Arial", 16, "bold"),
                      bg=equal_color, fg="black",
                      width=4, height=3,
                      relief=tk.RAISED, bd=3,
                      command=calculate)
btn_equal.grid(row=2, column=3, rowspan=2, padx=5, pady=5)

# Row 3
create_button("1", 3, 0, num_color, lambda: click_btn("1"))
create_button("2", 3, 1, num_color, lambda: click_btn("2"))
create_button("3", 3, 2, num_color, lambda: click_btn("3"))

# Row 4
create_button("0", 4, 0, num_color, lambda: click_btn("0"))
create_button(".", 4, 1, num_color, lambda: click_btn("."))
create_button("00", 4, 2, num_color, lambda: click_btn("00"))

# ---------------------------
root.mainloop()
