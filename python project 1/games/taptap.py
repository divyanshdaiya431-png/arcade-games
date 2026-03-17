import customtkinter as ctk
import random
import json

def play_taptap_gui():
    win = ctk.CTkToplevel()
    win.title("Tap Tap Bubble")
    win.geometry("450x650")
    win.configure(fg_color="#0F171E")
    win.attributes("-topmost", True)

    score = [0]
    time_left = [30]
    active_idx = [-1]
    timer_id = [None]
    buttons = []

    hud_frame = ctk.CTkFrame(win, fg_color="transparent")
    hud_frame.pack(pady=20, padx=30, fill="x")

    score_lbl = ctk.CTkLabel(hud_frame, text="Score: 0", font=("Helvetica", 24, "bold"), text_color="#3498DB")
    score_lbl.pack(side="left")

    time_lbl = ctk.CTkLabel(hud_frame, text="Time: 30s", font=("Helvetica", 24, "bold"), text_color="#E74C3C")
    time_lbl.pack(side="right")

    board_frame = ctk.CTkFrame(win, fg_color="transparent")
    board_frame.pack(pady=10)

    for i in range(16):
        b = ctk.CTkButton(board_frame, text="", width=75, height=75, corner_radius=15, fg_color="#2A2A2A", hover_color="#3A3A3A", command=lambda idx=i: cell_clicked(idx))
        b.grid(row=i//4, column=i%4, padx=6, pady=6)
        buttons.append(b)

    result_lbl = ctk.CTkLabel(win, text="Tap the Blue Bubble!", font=("Helvetica", 18))
    result_lbl.pack(pady=15)

    def spawn_bubble():
        if active_idx[0] != -1:
            buttons[active_idx[0]].configure(fg_color="#2A2A2A", hover_color="#3A3A3A")
        active_idx[0] = random.randint(0, 15)
        buttons[active_idx[0]].configure(fg_color="#3498DB", hover_color="#2980B9")

    def cell_clicked(idx):
        if time_left[0] <= 0: return
        if idx == active_idx[0]:
            score[0] += 1
            spawn_bubble()
        else:
            score[0] -= 1
        score_lbl.configure(text=f"Score: {score[0]}")

    def countdown():
        if time_left[0] > 0:
            time_left[0] -= 1
            time_lbl.configure(text=f"Time: {time_left[0]}s")
            timer_id[0] = win.after(1000, countdown)
        else:
            end_game()

    def end_game():
        for b in buttons: b.configure(state="disabled")
        result_lbl.configure(text=f"Final Score: {score[0]}", text_color="#F5B041", font=("Helvetica", 24, "bold"))
        try:
            with open("games/scores.json", "r") as f: scores = json.load(f)
            if score[0] > scores.get("taptap", 0):
                scores["taptap"] = score[0]
                result_lbl.configure(text=f"NEW HIGH SCORE: {score[0]}!", text_color="#2ECC71")
            with open("games/scores.json", "w") as f: json.dump(scores, f)
        except: pass

    spawn_bubble()
    countdown()

    nav_frame = ctk.CTkFrame(win, fg_color="transparent")
    nav_frame.pack(pady=20)

    def restart():
        if timer_id[0]: win.after_cancel(timer_id[0])
        win.destroy(); play_taptap_gui()

    def go_home():
        if timer_id[0]: win.after_cancel(timer_id[0])
        win.destroy()

    ctk.CTkButton(nav_frame, text="Play Again", command=restart, width=120, height=35).grid(row=0, column=0, padx=10)
    ctk.CTkButton(nav_frame, text="Main Menu", command=go_home, fg_color="#5A1A1A", hover_color="#7A1A1A", width=120, height=35).grid(row=0, column=1, padx=10)