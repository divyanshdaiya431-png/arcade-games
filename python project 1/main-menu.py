import customtkinter as ctk
import json
import os

from games.wordle import play_wordle_gui
from games.rps import play_rps_gui
from games.taptap import play_taptap_gui
from games.tictactoe import play_tictactoe_gui
from games.hangman import play_hangman_gui
from games.connect4 import play_connect4_gui
from games.memory import play_memory_gui

app = ctk.CTk()
app.geometry("500x700")
app.title("Python Arcade")
app.configure(fg_color="#0F171E")

SCORE_FILE = "games/scores.json"


def load_scores():
    default_scores = {"wordle": 0, "rps": 0, "taptap": 0, "tictactoe": 0, "hangman": 0}
    if not os.path.exists("games"): os.makedirs("games")
    if not os.path.exists(SCORE_FILE):
        with open(SCORE_FILE, "w") as f: json.dump(default_scores, f)

    with open(SCORE_FILE, "r") as f:
        scores = json.load(f)
        for game in default_scores:
            if game not in scores: scores[game] = 0
        return scores


def refresh_scoreboard(event=None):
    scores = load_scores()
    stats = (f"Wordle Wins: {scores['wordle']}   |   RPS Wins: {scores['rps']}\n"
             f"Tap Tap High: {scores['taptap']}   |   Tic-Tac-Toe Wins: {scores['tictactoe']}\n"
             f"Hangman Wins: {scores['hangman']}")
    score_text.configure(text=stats)


title = ctk.CTkLabel(app, text="PYTHON ARCADE", font=("Helvetica", 30, "bold"), text_color="#F5B041")
title.pack(pady=(30, 10))

score_frame = ctk.CTkFrame(app, fg_color="#2A2A2A", corner_radius=10)
score_frame.pack(pady=10, padx=20, fill="x")

ctk.CTkLabel(score_frame, text="GLOBAL STATS", font=("Helvetica", 12, "bold"), text_color="#7F8C8D").pack(pady=(10, 0))
score_text = ctk.CTkLabel(score_frame, text="", font=("Helvetica", 14, "bold"))
score_text.pack(pady=(5, 15))

refresh_scoreboard()
app.bind("<FocusIn>", refresh_scoreboard)

tabs = ctk.CTkTabview(app, width=350, height=350, fg_color="#2A2A2A", segmented_button_selected_color="#F5B041")
tabs.pack(pady=10)

tab_single = tabs.add("Single Player")
tab_pass = tabs.add("Pass & Play")


def create_btn(parent, text, command):
    btn = ctk.CTkButton(parent, text=text, font=("Helvetica", 18, "bold"), command=command, height=45, width=280)
    btn.pack(pady=10)


create_btn(tab_single, "Wordle", play_wordle_gui)
create_btn(tab_single, "Rock, Paper, Scissors", play_rps_gui)
create_btn(tab_single, "Tap Tap Bubble", play_taptap_gui)
create_btn(tab_single, "Hangman", play_hangman_gui)
create_btn(tab_single, "Tic-Tac-Toe (vs CPU)", lambda: play_tictactoe_gui("single"))
create_btn(tab_single, "Memory Match", play_memory_gui)


create_btn(tab_pass, "Tic-Tac-Toe (2 Player)", lambda: play_tictactoe_gui("pass"))
create_btn(tab_pass, "Connect 4", play_connect4_gui)

app.mainloop()