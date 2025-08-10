import tkinter as tk
import random

# List of words
word_list = ["python", "hangman", "keyboard", "computer", "laptop", "mouse"]
chosen_word = random.choice(word_list)
word_display = ["_"] * len(chosen_word)
lives = 6
guessed_letters = set()

# --- GUI Setup ---
root = tk.Tk()
root.title("🎮 Hangman Game")
root.geometry("400x500")
root.resizable(False, False)

# --- Functions ---
def update_display():
    word_label.config(text=" ".join(word_display))
    lives_label.config(text=f"Lives: {lives}")
    guessed_label.config(text="Guessed: " + " ".join(sorted(guessed_letters)))

def guess_letter(letter):
    global lives
    if letter in guessed_letters:
        return
    guessed_letters.add(letter)

    if letter in chosen_word:
        for i in range(len(chosen_word)):
            if chosen_word[i] == letter:
                word_display[i] = letter
    else:
        lives -= 1

    update_display()
    check_game_over()

def check_game_over():
    if "_" not in word_display:
        result_label.config(text="🎉 You Won!", fg="green")
        disable_buttons()
    elif lives == 0:
        result_label.config(text=f"💀 You Lost! Word was: {chosen_word}", fg="red")
        disable_buttons()

def disable_buttons():
    for btn in letter_buttons:
        btn.config(state=tk.DISABLED)

# --- GUI Elements ---
word_label = tk.Label(root, text=" ".join(word_display), font=("Arial", 24))
word_label.pack(pady=20)

lives_label = tk.Label(root, text=f"Lives: {lives}", font=("Arial", 14))
lives_label.pack()

guessed_label = tk.Label(root, text="Guessed: ", font=("Arial", 12))
guessed_label.pack(pady=10)

# Alphabet Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=10)
letter_buttons = []

for i, letter in enumerate("abcdefghijklmnopqrstuvwxyz"):
    btn = tk.Button(button_frame, text=letter, width=3, command=lambda l=letter: guess_letter(l))
    btn.grid(row=i // 9, column=i % 9, padx=2, pady=2)
    letter_buttons.append(btn)

result_label = tk.Label(root, text="", font=("Arial", 16))
result_label.pack(pady=20)

update_display()
root.mainloop()
