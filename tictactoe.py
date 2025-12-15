import tkinter as tk
from tkinter import messagebox

# Main window
root = tk.Tk()
root.title("Tic Tac Toe")
root.resizable(False, False)

current_player = "X"
buttons = [[None for _ in range(3)] for _ in range(3)]

def check_winner():
    # Check rows
    for row in buttons:
        if row[0]["text"] == row[1]["text"] == row[2]["text"] != "":
            return row[0]["text"]

    # Check columns
    for col in range(3):
        if (buttons[0][col]["text"] == buttons[1][col]["text"] ==
            buttons[2][col]["text"] != ""):
            return buttons[0][col]["text"]

    # Check diagonals
    if (buttons[0][0]["text"] == buttons[1][1]["text"] ==
        buttons[2][2]["text"] != ""):
        return buttons[0][0]["text"]

    if (buttons[0][2]["text"] == buttons[1][1]["text"] ==
        buttons[2][0]["text"] != ""):
        return buttons[0][2]["text"]

    return None

def check_draw():
    for row in buttons:
        for btn in row:
            if btn["text"] == "":
                return False
    return True

def on_click(row, col):
    global current_player

    if buttons[row][col]["text"] == "":
        buttons[row][col]["text"] = current_player

        winner = check_winner()
        if winner:
            messagebox.showinfo("Game Over", f"Player {winner} wins!")
            reset_game()
            return

        if check_draw():
            messagebox.showinfo("Game Over", "It's a draw!")
            reset_game()
            return

        current_player = "O" if current_player == "X" else "X"

def reset_game():
    global current_player
    current_player = "X"
    for row in buttons:
        for btn in row:
            btn["text"] = ""

# Create buttons
for r in range(3):
    for c in range(3):
        btn = tk.Button(root, text="", width=8, height=3,
                        font=("Arial", 24),
                        command=lambda r=r, c=c: on_click(r, c))
        btn.grid(row=r, column=c)
        buttons[r][c] = btn

root.mainloop()
