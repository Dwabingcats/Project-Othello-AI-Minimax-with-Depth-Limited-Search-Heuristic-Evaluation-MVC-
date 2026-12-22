# --- Game Constants ---
black = 'B'
white = 'W'

AI = 'B'
HUMAN = 'W'
EMPTY = ' '

blackscore = 0
whitescore = 0
N = 8
directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
corners = [0, 7, 56, 63]

# ==========================================
# STUDENT LAB SECTION (Complete TODOs 1 - 5)
# ==========================================

# def get_available_moves(board):
#     # TODO 1: Return a list of all indices (0-8) where board[i] is EMPTY.
#     # Example: [0, 2, 5, 8]
#     return [i for i in range(9) if board[i] == EMPTY]

def new_board():
    board = [EMPTY] * 64
    board[27] = board[36] = white
    board[28] = board[35] = black
    return board

def opponent(player):
    return black if player == white else white

def get_available_moves(board, move, player):
    moves = []
    for i in range(N):
        for j in range(N):
            if board[i * N + j] == EMPTY:
                for di, dj in directions:
                    x, y = i + di, j + dj
                    found_opponent = False
                    while 0 <= x < N and 0 <= y < N:
                        if board[x * N + y] == opponent(player):
                            found_opponent = True
                        elif board[x * N + y] == player and found_opponent:
                            moves.append(i * N + j)
                            break
                        else:
                            break
                        x += di
                        y += dj
    return moves

def get_flips(board, move, player):
    flips = []
    for di, dj in directions:
        x, y = move // N + di, move % N + dj
        temp_flips = []
        while 0 <= x < N and 0 <= y < N:
            idx = x * N + y
            if board[idx] == opponent(player):
                temp_flips.append(idx)
            elif board[idx] == player:
                flips.extend(temp_flips)
                break
            else:
                break
            x += di
            y += dj
    return flips

def apply_move(board, move, player):
    new = board[:]
    for i in get_flips(board, move, player) + [move]:
        new[i] = player
    return new

def is_game_over(board):
    return not get_available_moves(board, None, AI) and not get_available_moves(board, None, HUMAN)

def check_winner(board):
    global blackscore, whitescore
    blackscore = board.count(AI)
    whitescore = board.count(HUMAN)
    if not is_game_over(board):
        return None
    if blackscore > whitescore:
        return AI
    elif whitescore > blackscore:
        return HUMAN
    else:
        return 'Draw'

# --- MVC: MODEL (holds the game state; uses the rule functions above) ---
class Model:
    def __init__(self):
        self.reset()

    def reset(self):
        self.board = new_board()
        self.turn = black

    def play(self, move, player):
        self.board = apply_move(self.board, move, player)
        self.turn = opponent(player)

    def winner(self):
        return check_winner(self.board)
