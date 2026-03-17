import customtkinter as ctk
import random
import json


def play_tictactoe_gui(mode="single"):
    win = ctk.CTkToplevel()
    title_text = "Tic-Tac-Toe (vs CPU)" if mode == "single" else "Tic-Tac-Toe (Pass & Play)"
    win.title(title_text)
    win.geometry("400x550")
    win.configure(fg_color="#0F171E")
    win.attributes("-topmost", True)

    board = [""] * 9
    buttons = []
    game_active = [True]
    current_player = ["X"]

    start_text = "You are X" if mode == "single" else "Player X's Turn"
    title_lbl = ctk.CTkLabel(win, text=start_text, font=("Helvetica", 24, "bold"), text_color="#3498DB")
    title_lbl.pack(pady=20)

    grid_frame = ctk.CTkFrame(win, fg_color="transparent")
    grid_frame.pack(pady=10)

    def check_win_for(board_state, player):
        for a, b, c in [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]:
            if board_state[a] == board_state[b] == board_state[c] == player: return True
        return False

    def end_game(message, color, player_won=False):
        game_active[0] = False
        title_lbl.configure(text=message, text_color=color)
        if player_won and mode == "single":
            try:
                with open("games/scores.json", "r") as f:
                    scores = json.load(f)
                scores["tictactoe"] += 1
                with open("games/scores.json", "w") as f:
                    json.dump(scores, f)
            except:
                pass

    def get_best_cpu_move():
        for i in range(9):
            if board[i] == "":
                board[i] = "O"
                if check_win_for(board, "O"):
                    board[i] = "";
                    return i
                board[i] = ""
        for i in range(9):
            if board[i] == "":
                board[i] = "X"
                if check_win_for(board, "X"):
                    board[i] = "";
                    return i
                board[i] = ""
        if board[4] == "": return 4
        empty = [i for i, spot in enumerate(board) if spot == ""]
        return random.choice(empty) if empty else None

    def cpu_move():
        if not game_active[0]: return
        move = get_best_cpu_move()
        if move is not None:
            board[move] = "O"
            buttons[move].configure(text="O", text_color="#E74C3C")
            if check_win_for(board, "O"):
                end_game("CPU Wins!", "#E74C3C")
            elif "" not in board:
                end_game("It's a Tie!", "#F1C40F")

    def click(idx):
        if not game_active[0] or board[idx] != "": return

        if mode == "single":
            board[idx] = "X"
            buttons[idx].configure(text="X", text_color="#3498DB")
            if check_win_for(board, "X"):
                end_game("You Win!", "#2ECC71", True)
            elif "" not in board:
                end_game("It's a Tie!", "#F1C40F")
            else:
                win.after(400, cpu_move)

        elif mode == "pass":
            color = "#3498DB" if current_player[0] == "X" else "#E74C3C"
            board[idx] = current_player[0]
            buttons[idx].configure(text=current_player[0], text_color=color)
            if check_win_for(board, current_player[0]):
                end_game(f"Player {current_player[0]} Wins!", color)
            elif "" not in board:
                end_game("It's a Tie!", "#F1C40F")
            else:
                current_player[0] = "O" if current_player[0] == "X" else "X"
                next_color = "#3498DB" if current_player[0] == "X" else "#E74C3C"
                title_lbl.configure(text=f"Player {current_player[0]}'s Turn", text_color=next_color)

    for i in range(9):
        b = ctk.CTkButton(grid_frame, text="", width=90, height=90, font=("Helvetica", 40, "bold"), fg_color="#2A2A2A",
                          hover_color="#3A3A3A", command=lambda x=i: click(x))
        b.grid(row=i // 3, column=i % 3, padx=5, pady=5)
        buttons.append(b)