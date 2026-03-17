import customtkinter as ctk
import json


def play_connect4_gui():
    win = ctk.CTkToplevel()
    win.title("Connect 4 (Pass & Play)")
    win.geometry("550x650")
    win.configure(fg_color="#0F171E")
    win.attributes("-topmost", True)

    ROWS = 6
    COLS = 7
    board = [["" for _ in range(COLS)] for _ in range(ROWS)]
    buttons = []

    current_player = ["Red"]
    game_active = [True]
    is_animating = [False]  # <-- NEW: Locks the board while a piece falls!

    title_lbl = ctk.CTkLabel(win, text="Red's Turn", font=("Helvetica", 24, "bold"), text_color="#E74C3C")
    title_lbl.pack(pady=20)

    grid_frame = ctk.CTkFrame(win, fg_color="transparent")
    grid_frame.pack(pady=10)

    def check_win(player):
        for c in range(COLS - 3):
            for r in range(ROWS):
                if board[r][c] == player and board[r][c + 1] == player and board[r][c + 2] == player and board[r][
                    c + 3] == player: return True
        for c in range(COLS):
            for r in range(ROWS - 3):
                if board[r][c] == player and board[r + 1][c] == player and board[r + 2][c] == player and board[r + 3][
                    c] == player: return True
        for c in range(COLS - 3):
            for r in range(ROWS - 3):
                if board[r][c] == player and board[r + 1][c + 1] == player and board[r + 2][c + 2] == player and \
                        board[r + 3][c + 3] == player: return True
        for c in range(COLS - 3):
            for r in range(3, ROWS):
                if board[r][c] == player and board[r - 1][c + 1] == player and board[r - 2][c + 2] == player and \
                        board[r - 3][c + 3] == player: return True
        return False

    def finish_turn(target_row, col, color):
        board[target_row][col] = current_player[0]

        if check_win(current_player[0]):
            title_lbl.configure(text=f"{current_player[0]} Wins!", text_color=color)
            game_active[0] = False
            try:
                with open("games/scores.json", "r") as f:
                    scores = json.load(f)
                scores["connect4"] += 1
                with open("games/scores.json", "w") as f:
                    json.dump(scores, f)
            except Exception:
                pass
        else:
            if all(board[0][c] != "" for c in range(COLS)):
                title_lbl.configure(text="It's a Tie!", text_color="#7F8C8D")
                game_active[0] = False
            else:
                current_player[0] = "Yellow" if current_player[0] == "Red" else "Red"
                next_color = "#F1C40F" if current_player[0] == "Yellow" else "#E74C3C"
                title_lbl.configure(text=f"{current_player[0]}'s Turn", text_color=next_color)

        is_animating[0] = False  # Unlock the board for the next player!

    # --- NEW: The Animation Loop ---
    def animate_drop(col, current_row, target_row, color):
        # 1. Erase the piece from the previous row (if we aren't at the very top)
        if current_row > 0:
            prev_idx = (current_row - 1) * COLS + col
            buttons[prev_idx].configure(fg_color="#2A2A2A")

        # 2. Draw the piece in the current row
        curr_idx = current_row * COLS + col
        buttons[curr_idx].configure(fg_color=color)

        # 3. If we haven't hit the bottom, trigger the next frame in 40 milliseconds!
        if current_row < target_row:
            win.after(40, lambda: animate_drop(col, current_row + 1, target_row, color))
        else:
            # We hit the bottom! Lock it in and finish the turn.
            finish_turn(target_row, col, color)

    # -------------------------------

    def drop_piece(col):
        # Don't allow clicks if the game is over or a piece is currently falling
        if not game_active[0] or is_animating[0]: return

        target_row = -1
        for r in range(ROWS - 1, -1, -1):
            if board[r][col] == "":
                target_row = r
                break

        if target_row == -1: return

        is_animating[0] = True  # Lock the board
        color = "#E74C3C" if current_player[0] == "Red" else "#F1C40F"

        # Start the falling animation at row 0
        animate_drop(col, 0, target_row, color)

    for i in range(ROWS * COLS):
        row = i // COLS
        col = i % COLS
        b = ctk.CTkButton(grid_frame, text="", width=60, height=60, corner_radius=30,
                          fg_color="#2A2A2A", hover_color="#3A3A3A",
                          command=lambda c=col: drop_piece(c))
        b.grid(row=row, column=col, padx=4, pady=4)
        buttons.append(b)