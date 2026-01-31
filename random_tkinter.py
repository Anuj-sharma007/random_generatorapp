import tkinter as tk
import random

# main window
root = tk.Tk()
root.title("Random Generator")
root.geometry("350x350")

# heading
tk.Label(
    root,
    text="Random Generator",
    font=("Arial", 16, "bold")
).pack(pady=10)

# result display
result = tk.StringVar()
result.set("Choose an option")

tk.Label(
    root,
    textvariable=result,
    font=("Arial", 12)
).pack(pady=15)

# functions (same logic as your if-elif)
def toss_coin():
    result.set(random.choice(["Heads", "Tails"]))

def roll_dice():
    result.set(random.choice([1, 2, 3, 4, 5, 6]))

def lucky_draw():
    result.set(random.randint(1, 100))

def rock_paper_scissors():
    result.set(random.choice(["Rock", "Paper", "Scissors"]))

def exit_app():
    root.destroy()

# buttons
tk.Button(root, text="1. Toss a Coin", width=25, command=toss_coin).pack(pady=5)
tk.Button(root, text="2. Roll a Dice", width=25, command=roll_dice).pack(pady=5)
tk.Button(root, text="3. Lucky Draw", width=25, command=lucky_draw).pack(pady=5)
tk.Button(root, text="4. Rock Paper Scissors", width=25, command=rock_paper_scissors).pack(pady=5)
tk.Button(root, text="5. Exit", width=25, command=exit_app).pack(pady=10)

root.mainloop()
