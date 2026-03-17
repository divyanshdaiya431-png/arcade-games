import customtkinter as ctk
import random
import json
from english_words import get_english_words_set


def play_wordle_gui():
    wordle_win = ctk.CTkToplevel()
    wordle_win.title("Dynamic Wordle")
    wordle_win.geometry("550x750")
    wordle_win.configure(fg_color="#0F171E")
    wordle_win.attributes("-topmost", True)

    word_dict = {3: [], 4: [], 5: [], 6: [], 7: [], 8: [], 9: []}
    fallback = {
        3: ["CAT"], 4: ["BIRD"], 5: ["APPLE"], 6: ["PLANET"],
        7: ["DIAMOND"], 8: ["COMPUTER"], 9: ["BEAUTIFUL"]
    }

    try:
        raw_words = get_english_words_set(['web2'], lower=False)
        for word in raw_words:
            clean_word = str(word).strip().upper()
            length = len(clean_word)
            if clean_word.isalpha() and clean_word.isascii() and 3 <= length <= 9:
                word_dict[length].append(clean_word)
    except Exception:
        pass

    for i in range(3, 10):
        if not word_dict[i]: word_dict[i] = fallback[i]

    secret_word = ""
    current_attempt = [0]
    rows = []

    ctrl_frame = ctk.CTkFrame(wordle_win, fg_color="transparent")
    ctrl_frame.pack(pady=10)
    ctk.CTkLabel(ctrl_frame, text="Word Length: ", font=("Helvetica", 16)).grid(row=0, column=0, padx=5)

    board_frame = ctk.CTkFrame(wordle_win, fg_color="transparent")
    board_frame.pack(pady=10)

    entry = ctk.CTkEntry(wordle_win, placeholder_text="Type guess...", width=200, font=("Helvetica", 16))
    entry.pack(pady=10)

    result_lbl = ctk.CTkLabel(wordle_win, text="", font=("Helvetica", 18, "bold"))
    result_lbl.pack(pady=5)

    def start_new_game(choice_length):
        nonlocal secret_word, rows
        length = int(choice_length)

        secret_word = random.choice(word_dict[length])
        current_attempt[0] = 0
        rows.clear()

        result_lbl.configure(text="")
        entry.configure(state="normal")
        entry.delete(0, 'end')
        entry.focus()

        for widget in board_frame.winfo_children(): widget.destroy()

        for r in range(6):
            row_labels = []
            for c in range(length):
                lbl = ctk.CTkLabel(board_frame, text="", width=45, height=45, fg_color="#2A2A2A", corner_radius=5,
                                   font=("Helvetica", 22, "bold"))
                lbl.grid(row=r, column=c, padx=3, pady=3)
                row_labels.append(lbl)
            rows.append(row_labels)

    def submit_guess(event=None):
        guess = entry.get().upper()
        target_length = len(secret_word)

        if len(guess) != target_length:
            result_lbl.configure(text=f"Must be {target_length} letters!", text_color="#F5B041")
            return

        if guess not in word_dict[target_length]:
            result_lbl.configure(text="Not in word list!", text_color="#E74C3C")
            return

        row = rows[current_attempt[0]]

        for i, char in enumerate(guess):
            row[i].configure(text=char)
            if char == secret_word[i]:
                row[i].configure(fg_color="#2ECC71", text_color="black")
            elif char in secret_word:
                row[i].configure(fg_color="#F1C40F", text_color="black")
            else:
                row[i].configure(fg_color="#444444", text_color="white")

        if guess == secret_word:
            result_lbl.configure(text="✨ YOU WON! ✨", text_color="#2ECC71")
            entry.configure(state="disabled")
            try:
                with open("games/scores.json", "r") as f:
                    scores = json.load(f)
                scores["wordle"] += 1
                with open("games/scores.json", "w") as f:
                    json.dump(scores, f)
            except:
                pass
        elif current_attempt[0] == 5:
            result_lbl.configure(text=f"💀 LOST! Word: {secret_word}", text_color="#E74C3C")
            entry.configure(state="disabled")
        else:
            result_lbl.configure(text="")

        current_attempt[0] += 1
        entry.delete(0, 'end')

    entry.bind("<Return>", submit_guess)

    ctk.CTkButton(wordle_win, text="Submit", command=submit_guess, fg_color="#F5B041", text_color="black").pack(pady=5)

    length_menu = ctk.CTkOptionMenu(ctrl_frame, values=["3", "4", "5", "6", "7", "8", "9"], command=start_new_game,
                                    fg_color="#2A2A2A", button_color="#F5B041")
    length_menu.grid(row=0, column=1)
    length_menu.set("5")

    nav_frame = ctk.CTkFrame(wordle_win, fg_color="transparent")
    nav_frame.pack(pady=20)

    ctk.CTkButton(nav_frame, text="Restart", command=lambda: start_new_game(length_menu.get()), width=120).grid(row=0,
                                                                                                                column=0,
                                                                                                                padx=10)
    ctk.CTkButton(nav_frame, text="Main Menu", command=wordle_win.destroy, fg_color="#5A1A1A", hover_color="#7A1A1A",
                  width=120).grid(row=0, column=1, padx=10)

    start_new_game("5")