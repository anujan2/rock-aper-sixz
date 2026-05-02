import tkinter as tk
import random

# choices
choices = ["Rock", "Paper", "Scissors"]

def play(user_choice):
    comp_choice = random.choice(choices)

    result_text.set("You chose: " + user_choice + "\nComputer chose: " + comp_choice)

    if user_choice == comp_choice:
        result.set("It's a tie!")
    elif (user_choice == "Rock" and comp_choice == "Scissors") or \
         (user_choice == "Paper" and comp_choice == "Rock") or \
         (user_choice == "Scissors" and comp_choice == "Paper"):
        result.set("You win!")
    else:
        result.set("Computer wins!")

# window
window = tk.Tk()
window.title("Rock Paper Scissors")

# title label
title = tk.Label(window, text="Rock Paper Scissors Game", font=("Arial", 16))
title.pack(pady=10)

# result text
result_text = tk.StringVar()
result_label = tk.Label(window, textvariable=result_text, font=("Arial", 12))
result_label.pack()

# win/lose text
result = tk.StringVar()
result_label2 = tk.Label(window, textvariable=result, font=("Arial", 14))
result_label2.pack(pady=10)

# buttons
btn_frame = tk.Frame(window)
btn_frame.pack()

rock_btn = tk.Button(btn_frame, text="Rock", width=10, command=lambda: play("Rock"))
rock_btn.grid(row=0, column=0, padx=5)

paper_btn = tk.Button(btn_frame, text="Paper", width=10, command=lambda: play("Paper"))
paper_btn.grid(row=0, column=1, padx=5)

scissors_btn = tk.Button(btn_frame, text="Scissors", width=10, command=lambda: play("Scissors"))
scissors_btn.grid(row=0, column=2, padx=5)

window.mainloop()