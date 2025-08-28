import tkinter as tk

# Constants for Game Markers and Colors
MARK1 = 'O'  # 0 for Player 1 (O)
MARK2 = 'X' # X Cross for Player 2 (X)
PLACEHOLDER = ' '
BG = "#141421"  # Dark background color
BTN_BG = "#2f2f61"  # Dark button color
TEXT_COLOR = "#ffcc00"  # Bright yellow for text
X_COLOR = "white"  # White for X
O_COLOR = "black"  # Black for O
PLAYER1_COLOR = "#33ffcc"  # Cyan for Player 1 (O)
PLAYER2_COLOR = "#ff6600"  # Orange for Player 2 (X)
WIN_COLOR = "#33ffcc"  # Cyan for win text
DRAW_COLOR = "#ff9933"  # Orange for draw text

# Font Styles
BODY = ("Helvetica", 16)
HEAD = ("Courier New", 28, "bold")
GIANT = ("Verdana", 38, "bold")

# Variables
current_mark = ''
player1 = ''
player2 = ''
current_player_identifier = 0
game_over = False
check_table = [[False]*3 for _ in range(3)]
grid_buttons = {}

# Win Combinations
wins = [
    [(0, 0), (0, 1), (0, 2)],
    [(1, 0), (1, 1), (1, 2)],
    [(2, 0), (2, 1), (2, 2)],
    [(0, 0), (1, 0), (2, 0)],
    [(0, 1), (1, 1), (2, 1)],
    [(0, 2), (1, 2), (2, 2)],
    [(0, 0), (1, 1), (2, 2)],
    [(0, 2), (1, 1), (2, 0)]
]

# Main Window
window = tk.Tk()
window.title("Tic Tac Toe Game")
window.geometry("720x600")
window.configure(bg=BG)

# Canvas
canvas = tk.Canvas(width=720, height=600, bg=BG, highlightthickness=0)
canvas.grid(row=0, column=0, rowspan=6, columnspan=7)

# Labels and Entry
heading = tk.Label(text="Tic Tac Toe", font=HEAD, bg=BG, fg=TEXT_COLOR)
player1_name_display = tk.Label(font=BODY, bg=BG, fg=TEXT_COLOR)
player2_name_display = tk.Label(font=BODY, bg=BG, fg=TEXT_COLOR)
turn = tk.Label(font=BODY, bg=BG, fg="#00ffcc")
status = tk.Label(text="Status: ", font=BODY, bg=BG, fg=TEXT_COLOR)
reset_btn = tk.Button(text="Reset Game", font=BODY, bg=BTN_BG, fg=TEXT_COLOR, relief="raised", bd=5)
name_entry1 = tk.Entry(width=30, font=BODY, fg="gray", bg="#333333", bd=3)
name_entry2 = tk.Entry(width=30, font=BODY, fg="gray", bg="#333333", bd=3)
begin_btn = tk.Button(text="Begin", font=BODY, bg="#0099ff", fg="white", relief="raised", bd=5)

# Create Input Placeholders
def create_input_placeholder():
    name_entry1.insert(0, 'Enter Name of Player 1')
    name_entry1.config(fg="Black")
    name_entry2.insert(0, 'Enter Name of Player 2')
    name_entry2.config(fg="Purple")

def remove_input_placeholder(event):
    if event.widget.get() == 'Enter Name of Player 1' or event.widget.get() == 'Enter Name of Player 2':
        event.widget.delete(0, tk.END)
        event.widget.config(fg="white")

name_entry1.bind('<FocusIn>', remove_input_placeholder)
name_entry2.bind('<FocusIn>', remove_input_placeholder)
create_input_placeholder()

# Grid Map
rows = {0: 0, 2: 1, 4: 2}
cols = {1: 0, 3: 1, 5: 2}

# Game Board Display
def display_game_board(p1, p2):
    player1_name_display.config(text=f"Player1 ({MARK1}): {p1}", fg=PLAYER1_COLOR)
    player2_name_display.config(text=f"Player2 ({MARK2}): {p2}", fg=PLAYER2_COLOR)
    heading.grid(row=0, column=0, sticky="w", padx=10)
    player1_name_display.grid(row=1, column=0, sticky="w", padx=10)
    player2_name_display.grid(row=2, column=0, sticky="w", padx=10)
    turn.grid(row=3, column=0, sticky="w", padx=10)
    status.grid(row=4, column=0, sticky="w", padx=10)
    reset_btn.grid(row=5, column=0, sticky="w", padx=10)

    grid = [
        (0, 1), (0, 3), (0, 5),
        (2, 1), (2, 3), (2, 5),
        (4, 1), (4, 3), (4, 5)
    ]
    for idx, (r, c) in enumerate(grid):
        btn = tk.Button(
            text=PLACEHOLDER,
            font=GIANT,
            fg=TEXT_COLOR,
            bg=BTN_BG,
            activebackground="#4a4a7f",
            relief="groove",
            borderwidth=4
        )
        btn.grid(row=r, column=c, ipadx=10, ipady=10, padx=5, pady=5)
        btn.bind("<Button-1>", place_mark)
        grid_buttons[idx] = btn

# Start Game
def destroy_welcome():
    val1 = name_entry1.get()
    val2 = name_entry2.get()
    name_entry1.destroy()
    name_entry2.destroy()
    begin_btn.destroy()
    display_game_board(val1, val2)
    set_initials(val1, val2)

def set_initials(name1, name2):
    global player1, player2, current_player_identifier, current_mark
    player1 = name1
    player2 = name2
    current_player_identifier = 0
    current_mark = change_turn()

# Turn Change
def change_turn():
    global current_player_identifier
    mark = MARK1 if current_player_identifier % 2 == 0 else MARK2
    turn.config(text=f"{player1 if mark == MARK1 else player2}'s Turn: {mark}")
    current_player_identifier += 1
    return mark

# Mark Placement
def place_mark(event):
    global current_mark, game_over
    if game_over: return
    r = rows.get(event.widget.grid_info()['row'])
    c = cols.get(event.widget.grid_info()['column'])
    if check_table[r][c] == False:
        check_table[r][c] = current_mark
        color = PLAYER1_COLOR if current_mark == MARK1 else PLAYER2_COLOR
        event.widget.config(text=current_mark, fg=color, activebackground="#4a4a7f")
        result = check_win()
        if result == 1:
            status.config(text=f"{player1} Won!", fg=WIN_COLOR)
            game_over = True
        elif result == 2:
            status.config(text=f"{player2} Won!", fg=WIN_COLOR)
            game_over = True
        elif all(False not in row for row in check_table):
            status.config(text="Draw!", fg=DRAW_COLOR)
            game_over = True
        else:
            current_mark = change_turn()
    else:
        status.config(text="Invalid move", fg="red")

# Check Win
def check_win():
    for line in wins:
        a, b, c = line
        m = check_table[a[0]][a[1]]
        if m and check_table[b[0]][b[1]] == m and check_table[c[0]][c[1]] == m:
            return 1 if m == MARK1 else 2
    return 0

# Reset Game
def reset_game():
    global check_table, current_mark, current_player_identifier, game_over
    check_table = [[False]*3 for _ in range(3)]
    current_player_identifier = 0
    current_mark = change_turn()
    game_over = False
    for btn in grid_buttons.values():
        btn.config(text=PLACEHOLDER, fg=TEXT_COLOR)
    status.config(text="Status: ", fg=TEXT_COLOR)

reset_btn.config(command=reset_game)

# Welcome Screen Layout
name_entry1.grid(row=2, column=2, columnspan=3, sticky='ew', padx=10, pady=10)
name_entry2.grid(row=3, column=2, columnspan=3, sticky='ew', padx=10, pady=10)
begin_btn.grid(row=4, column=2, columnspan=3, sticky='ew', padx=10, pady=20)
begin_btn.config(command=destroy_welcome)

# Launch the App
window.mainloop()
