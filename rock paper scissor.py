import tkinter as tk
import random

# ---------------- Window Setup ----------------
window = tk.Tk()
window.title("Rock Paper Scissors Game")
window.geometry("500x500")
window.configure(bg="#1e3d59")  # blue background

# Center window on screen
window.update_idletasks()
x = (window.winfo_screenwidth() // 2) - (500 // 2)
y = (window.winfo_screenheight() // 2) - (500 // 2)
window.geometry(f"500x500+{x}+{y}")

# ---------------- Title ----------------
title = tk.Label(
    window,
    text="Rock Paper Scissors",
    font=("Arial", 24, "bold"),
    bg="#1e3d59",
    fg="white"
)
title.pack(pady=20)

# ---------------- Result Box ----------------
result_label = tk.Label(
    window,
    text="Make Your Move!",
    font=("Arial", 16, "bold"),
    bg="#f5f0e1",
    fg="#1e3d59",
    width=30,
    height=4
)
result_label.pack(pady=20)

choices = ["rock", "paper", "scissors"]

# ---------------- Game Logic ----------------
def play(user_choice):
    computer_choice = random.choice(choices)

    if user_choice == computer_choice:
        result_label.config(
            text=f"You: {user_choice}\nComputer: {computer_choice}\nIt's a Tie!",
            bg="#f39c12",  # orange
            fg="white"
        )

    elif (
        (user_choice == "rock" and computer_choice == "scissors") or
        (user_choice == "paper" and computer_choice == "rock") or
        (user_choice == "scissors" and computer_choice == "paper")
    ):
        result_label.config(
            text=f"You: {user_choice}\nComputer: {computer_choice}\nYou Win!",
            bg="#2ecc71",  # green
            fg="white"
        )

    else:
        result_label.config(
            text=f"You: {user_choice}\nComputer: {computer_choice}\nYou Lose!",
            bg="#e74c3c",  # red
            fg="white"
        )

# ---------------- Buttons Frame ----------------
btn_frame = tk.Frame(window, bg="#1e3d59")
btn_frame.pack(pady=20)

btn_style = {
    "font": ("Arial", 14, "bold"),
    "width": 12,
    "height": 2,
    "bg": "#3498db",
    "fg": "white"
}

tk.Button(btn_frame, text="Rock", command=lambda: play("rock"), **btn_style).grid(row=0, column=0, padx=10)
tk.Button(btn_frame, text="Paper", command=lambda: play("paper"), **btn_style).grid(row=0, column=1, padx=10)
tk.Button(btn_frame, text="Scissors", command=lambda: play("scissors"), **btn_style).grid(row=0, column=2, padx=10)

# ---------------- Footer ----------------
footer = tk.Label(
    window,
    text="Python Mini Game",
    font=("Arial", 10),
    bg="#1e3d59",
    fg="white"
)
footer.pack(side="bottom", pady=10)

window.mainloop()
