import customtkinter as ctk
import random
import json
from english_words import get_english_words_set

def play_hangman_gui():
    win = ctk.CTkToplevel()
    win.title("Hangman")
    win.geometry("500x750")
    win.configure(fg_color="#0F171E")
    win.attributes("-topmost", True)

    try:
        raw = get_english_words_set(['web2'], lower=False)
        words = [str(w).strip().upper() for w in raw if w.isalpha() and w.isascii() and 5 <= len(w) <= 8]
    except Exception:
        words = ["PYTHON", "ARCADE", "DEVELOPER", "GAMING"]

    secret = random.choice(words)
    guessed_letters = set()
    mistakes = [0]
    max_mistakes = 6

    stages = [
        "   +---+\n   |   |\n       |\n       |\n       |\n       |\n=========",
        "   +---+\n   |   |\n   O   |\n       |\n       |\n       |\n=========",
        "   +---+\n   |   |\n   O   |\n   |   |\n       |\n       |\n=========",
        "   +---+\n   |   |\n   O   |\n  /|   |\n       |\n       |\n=========",
        "   +---+\n   |   |\n   O   |\n  /|\\  |\n       |\n       |\n=========",
        "   +---+\n   |   |\n   O   |\n  /|\\  |\n  /    |\n       |\n=========",
        "   +---+\n   |   |\n   O   |\n  /|\\  |\n  / \\  |\n       |\n========="
    ]

    art_lbl = ctk.CTkLabel(win, text=stages[0], font=("Courier", 20, "bold"), text_color="#7F8C8D")
    art_lbl.pack(pady=(20, 10))

    # FIXED: Forced text_color="white" so it is clearly visible
    word_lbl = ctk.CTkLabel(win, text=" ".join(["_"] * len(secret)), font=("Helvetica", 36, "bold"), text_color="white")
    word_lbl.pack(pady=10)

    msg_lbl = ctk.CTkLabel(win, text="Select a letter!", font=("Helvetica", 18), text_color="white")
    msg_lbl.pack(pady=5)

    # --- NEW: Interactive On-Screen Keyboard ---
    keyboard_frame = ctk.CTkFrame(win, fg_color="transparent")
    keyboard_frame.pack(pady=15)

    keyboard_buttons = {}

    def guess_letter(letter):
        if mistakes[0] >= max_mistakes or "_" not in word_lbl.cget("text"):
            return

        if letter in guessed_letters:
            return

        guessed_letters.add(letter)
        btn = keyboard_buttons[letter]

        if letter in secret:
            btn.configure(fg_color="#2ECC71", text_color="black", state="disabled") # Green
            msg_lbl.configure(text="Good guess!", text_color="#2ECC71")
        else:
            mistakes[0] += 1
            btn.configure(fg_color="#E74C3C", text_color="black", state="disabled") # Red
            msg_lbl.configure(text=f"Wrong! {max_mistakes - mistakes[0]} tries left.", text_color="#E74C3C")
            art_lbl.configure(text=stages[mistakes[0]])

        display = " ".join([char if char in guessed_letters else "_" for char in secret])
        word_lbl.configure(text=display)

        if "_" not in display:
            msg_lbl.configure(text="YOU SURVIVED!", text_color="#2ECC71", font=("Helvetica", 22, "bold"))
            try:
                with open("games/scores.json", "r") as f: scores = json.load(f)
                scores["hangman"] += 1
                with open("games/scores.json", "w") as f: json.dump(scores, f)
            except Exception: pass
        elif mistakes[0] >= max_mistakes:
            msg_lbl.configure(text=f"GAME OVER! Word was: {secret}", text_color="#E74C3C")

    # Draw the A-Z Grid
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    for i, char in enumerate(alphabet):
        row = i // 7
        col = i % 7
        b = ctk.CTkButton(keyboard_frame, text=char, width=40, height=40, font=("Helvetica", 16, "bold"),
                          fg_color="#2A2A2A", hover_color="#3A3A3A",
                          command=lambda c=char: guess_letter(c))
        b.grid(row=row, column=col, padx=4, pady=4)
        keyboard_buttons[char] = b
    # -------------------------------------------

    nav_frame = ctk.CTkFrame(win, fg_color="transparent")
    nav_frame.pack(pady=20)

    ctk.CTkButton(nav_frame, text="Play Again", command=lambda: [win.destroy(), play_hangman_gui()], width=120, height=35).grid(row=0, column=0, padx=10)
    ctk.CTkButton(nav_frame, text="Main Menu", command=win.destroy, fg_color="#5A1A1A", hover_color="#7A1A1A", width=120, height=35).grid(row=0, column=1, padx=10)