import customtkinter as ctk
import random
import json


def play_memory_gui():
    win = ctk.CTkToplevel()
    win.title("Memory Match")
    win.geometry("450x600")
    win.configure(fg_color="#0F171E")
    win.attributes("-topmost", True)

    # 8 pairs of emojis
    emojis = ["🍎", "🚀", "💎", "🎸", "🐶", "🍕", "🚗", "🌟"] * 2
    random.shuffle(emojis)

    buttons = []
    first_pick = [None]  # Stores the index of the first card clicked
    matches_found = [0]
    moves = [0]
    is_locked = [False]  # Prevents clicking while cards are flipping back

    title_lbl = ctk.CTkLabel(win, text="Moves: 0", font=("Helvetica", 24, "bold"), text_color="#3498DB")
    title_lbl.pack(pady=20)

    grid_frame = ctk.CTkFrame(win, fg_color="transparent")
    grid_frame.pack(pady=10)

    def hide_cards(idx1, idx2):
        buttons[idx1].configure(text="", fg_color="#2A2A2A", state="normal")
        buttons[idx2].configure(text="", fg_color="#2A2A2A", state="normal")
        is_locked[0] = False

    def click_card(idx):
        if is_locked[0] or buttons[idx].cget("text") != "":
            return

        # Reveal the card
        buttons[idx].configure(text=emojis[idx], fg_color="#3498DB", state="disabled")

        if first_pick[0] is None:
            # This is the first card picked
            first_pick[0] = idx
        else:
            # This is the second card picked
            moves[0] += 1
            title_lbl.configure(text=f"Moves: {moves[0]}")

            idx1 = first_pick[0]
            idx2 = idx
            first_pick[0] = None

            if emojis[idx1] == emojis[idx2]:
                # It's a match!
                buttons[idx1].configure(fg_color="#2ECC71")
                buttons[idx2].configure(fg_color="#2ECC71")
                matches_found[0] += 1

                if matches_found[0] == 8:
                    title_lbl.configure(text=f"You Won in {moves[0]} Moves!", text_color="#F5B041")
                    try:
                        with open("games/scores.json", "r") as f:
                            scores = json.load(f)
                        scores["memory"] += 1
                        with open("games/scores.json", "w") as f:
                            json.dump(scores, f)
                    except Exception:
                        pass
            else:
                # Not a match. Lock the board and hide them after 1 second
                is_locked[0] = True
                win.after(1000, lambda: hide_cards(idx1, idx2))

    # Build the 4x4 Grid
    for i in range(16):
        row = i // 4
        col = i % 4
        b = ctk.CTkButton(grid_frame, text="", width=80, height=80, font=("Helvetica", 36),
                          fg_color="#2A2A2A", hover_color="#3A3A3A",
                          command=lambda x=i: click_card(x))
        b.grid(row=row, column=col, padx=5, pady=5)
        buttons.append(b)