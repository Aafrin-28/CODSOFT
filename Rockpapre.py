import tkinter as tk
import random

# ---------------------------
# GAME LOGIC
# ---------------------------

choices = ["Rock", "Paper", "Scissor"]

user_score = 0
comp_score = 0


def play(choice):
    global user_score, comp_score

    computer_choice = random.choice(choices)

    user_choice_label.config(text=f"You chose: {choice}")
    comp_choice_label.config(text=f"Computer chose: {computer_choice}")

    # Determine Winner
    if choice == computer_choice:
        result = "It's a Tie!"
        color = "#ffcc00"
    elif (
        (choice == "Rock" and computer_choice == "Scissor") or
        (choice == "Scissor" and computer_choice == "Paper") or
        (choice == "Paper" and computer_choice == "Rock")
    ):
        result = "You Win! 🎉"
        user_score += 1
        color = "#33cc33"
    else:
        result = "You Lose! 😢"
        comp_score += 1
        color = "#ff3300"

    result_label.config(text=result, fg=color)
    score_label.config(text=f"Score  You: {user_score}  |  Computer: {comp_score}")

    animate_result()


# ---------------------------
# ANIMATION
# ---------------------------

def animate_result(step=0):
    glow_colors = ["#ffffff", "#ffe6e6", "#ffcccc", "#ffb3b3", "#ff9999"]

    if step >= len(glow_colors):
        result_label.config(bg="#222222")
        return

    result_label.config(bg=glow_colors[step])
    root.after(80, lambda: animate_result(step + 1))


# ---------------------------
# HOVER EFFECT FOR BUTTONS
# ---------------------------

def on_enter_button(event):
    event.widget.config(bg=event.widget.hover_color)


def on_leave_button(event):
    event.widget.config(bg=event.widget.default_color)


# ---------------------------
# GUI SETUP
# ---------------------------

root = tk.Tk()
root.title("🎮 Rock Paper Scissors")
root.geometry("520x600")
root.configure(bg="#222222")  # Dark base

# Title
title_label = tk.Label(
    root,
    text="🎮 Rock Paper Scissor 🎮",
    font=("Arial Rounded MT Bold", 28),
    bg="#222222",
    fg="#66ccff"
)
title_label.pack(pady=20)

# Choice display labels
user_choice_label = tk.Label(root, text="You chose: ", font=("Arial", 18),
                             bg="#222222", fg="#ff99cc")
user_choice_label.pack(pady=10)

comp_choice_label = tk.Label(root, text="Computer chose: ", font=("Arial", 18),
                             bg="#222222", fg="#ff99cc")
comp_choice_label.pack(pady=10)

# Result label
result_label = tk.Label(root, text="", font=("Arial", 22, "bold"),
                        bg="#222222", fg="#ffffff")
result_label.pack(pady=20)

# Score label
score_label = tk.Label(root, text="Score  You: 0 | Computer: 0",
                       font=("Arial", 20),
                       bg="#222222", fg="#66ff66")
score_label.pack(pady=10)


# Buttons
def create_button(text, color, hover, command):
    btn = tk.Button(
        root,
        text=text,
        command=command,
        font=("Arial", 18, "bold"),
        width=12,
        bg=color,
        fg="white",
        relief=tk.FLAT,
        bd=0
    )
    btn.default_color = color
    btn.hover_color = hover
    btn.bind("<Enter>", on_enter_button)
    btn.bind("<Leave>", on_leave_button)
    return btn


btn_rock = create_button("Rock 🪨", "#ff6666", "#ff4d4d", lambda: play("Rock"))
btn_paper = create_button("Paper 📄", "#66b3ff", "#3399ff", lambda: play("Paper"))
btn_scissors = create_button("Scissor ✂️", "#66ff99", "#33ff77", lambda: play("Scissor"))

btn_rock.pack(pady=10)
btn_paper.pack(pady=10)
btn_scissors.pack(pady=10)


# Play Again
def reset_game():
    global user_score, comp_score
    user_score = 0
    comp_score = 0
    user_choice_label.config(text="You chose: ")
    comp_choice_label.config(text="Computer chose: ")
    result_label.config(text="", bg="#222222")
    score_label.config(text="Score  You: 0 | Computer: 0")


reset_button = create_button("Reset Game 🔄", "#cc33ff", "#b300ff", reset_game)
reset_button.pack(pady=25)


root.mainloop()
