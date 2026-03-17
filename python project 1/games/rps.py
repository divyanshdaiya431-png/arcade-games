import customtkinter as ctk
import random
import json


def play_rps_gui():
    rps_win = ctk.CTkToplevel()
    rps_win.title("Rock, Paper, Scissors")
    rps_win.geometry("480x680")

    # FIXED: This prevents the window from being maximized, fixing the blank screen bug!
    rps_win.resizable(False, False)

    rps_win.configure(fg_color="#0F171E")
    rps_win.attributes("-topmost", True)

    user_score = [0]
    comp_score = [0]

    title_lbl = ctk.CTkLabel(rps_win, text="FIRST TO 3 WINS", font=("Helvetica", 16, "bold"), text_color="#7F8C8D")
    title_lbl.pack(pady=(30, 0))

    score_lbl = ctk.CTkLabel(rps_win, text="0  -  0", font=("Helvetica", 45, "bold"), text_color="#F5B041")
    score_lbl.pack(pady=5)

    arena_frame = ctk.CTkFrame(rps_win, fg_color="transparent")
    arena_frame.pack(pady=30)

    player_icon = ctk.CTkLabel(arena_frame, text="---", font=("Helvetica", 24, "bold"), width=160, text_color="#7F8C8D")
    player_icon.grid(row=0, column=0, padx=10)

    vs_lbl = ctk.CTkLabel(arena_frame, text="VS", font=("Helvetica", 18, "bold"), text_color="#7F8C8D")
    vs_lbl.grid(row=0, column=1)

    cpu_icon = ctk.CTkLabel(arena_frame, text="---", font=("Helvetica", 24, "bold"), width=160, text_color="#7F8C8D")
    cpu_icon.grid(row=0, column=2, padx=10)

    result_lbl = ctk.CTkLabel(rps_win, text="Choose your weapon!", font=("Helvetica", 24, "bold"), text_color="white")
    result_lbl.pack(pady=10)

    def play(user_choice):
        for b in buttons: b.configure(state="disabled")

        player_icon.configure(text="---", text_color="#7F8C8D")
        cpu_icon.configure(text="---", text_color="#7F8C8D")

        def countdown(step):
            if step == 3:
                result_lbl.configure(text="READY...", text_color="white")
                rps_win.after(400, lambda: countdown(2))
            elif step == 2:
                result_lbl.configure(text="SET...", text_color="white")
                rps_win.after(400, lambda: countdown(1))
            elif step == 1:
                result_lbl.configure(text="SHOOT!", text_color="#F5B041")
                rps_win.after(300, reveal_winner)

        def reveal_winner():
            comp_choice = random.choice(["ROCK", "PAPER", "SCISSORS"])

            player_icon.configure(text=user_choice, text_color="#3498DB")
            cpu_icon.configure(text=comp_choice, text_color="#E74C3C")

            if user_choice == comp_choice:
                res = "IT'S A TIE!"
                text_col = "#F1C40F"
            elif (user_choice == "ROCK" and comp_choice == "SCISSORS") or \
                    (user_choice == "PAPER" and comp_choice == "ROCK") or \
                    (user_choice == "SCISSORS" and comp_choice == "PAPER"):
                res = "YOU WIN THE ROUND!"
                text_col = "#2ECC71"
                user_score[0] += 1
            else:
                res = "CPU WINS THE ROUND!"
                text_col = "#E74C3C"
                comp_score[0] += 1

            score_lbl.configure(text=f"{user_score[0]}  -  {comp_score[0]}")
            result_lbl.configure(text=res, text_color=text_col)

            if user_score[0] == 3 or comp_score[0] == 3:
                if user_score[0] == 3:
                    final = "🏆 YOU ARE THE CHAMPION!"
                    try:
                        with open("games/scores.json", "r") as f:
                            scores = json.load(f)
                        scores["rps"] += 1
                        with open("games/scores.json", "w") as f:
                            json.dump(scores, f)
                    except Exception:
                        pass
                else:
                    final = "💀 GAME OVER. CPU WINS."
                result_lbl.configure(text=final, text_color="#F5B041", font=("Helvetica", 24, "bold"))
            else:
                for b in buttons: b.configure(state="normal")

        countdown(3)

    btn_frame = ctk.CTkFrame(rps_win, fg_color="transparent")
    btn_frame.pack(pady=20)

    buttons = []
    for choice in ["ROCK", "PAPER", "SCISSORS"]:
        b = ctk.CTkButton(btn_frame, text=choice, font=("Helvetica", 18, "bold"), command=lambda c=choice: play(c),
                          fg_color="#2A2A2A", hover_color="#3A3A3A", border_color="#F5B041", border_width=2, height=45)
        b.pack(pady=8, ipadx=40)
        buttons.append(b)

    nav_frame = ctk.CTkFrame(rps_win, fg_color="transparent")
    nav_frame.pack(pady=10)

    ctk.CTkButton(nav_frame, text="Play Again", command=lambda: [rps_win.destroy(), play_rps_gui()], width=120,
                  height=35).grid(row=0, column=0, padx=10)
    ctk.CTkButton(nav_frame, text="Main Menu", command=rps_win.destroy, fg_color="#5A1A1A", hover_color="#7A1A1A",
                  width=120, height=35).grid(row=0, column=1, padx=10)