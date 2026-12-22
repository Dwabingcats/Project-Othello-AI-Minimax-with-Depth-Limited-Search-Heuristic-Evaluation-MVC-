# othello.py - the rules of Othello. No pygame and no bot code in here.

black = 'B'
white = 'W'
EMPTY = ' '

N = 8
directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
corners = [0, 7, 56, 63]


def new_board():
    board = [EMPTY] * 64
    board[27] = board[36] = white
    board[28] = board[35] = black
    return board


def opponent(player):
    return black if player == white else white


def get_flips(board, move, player):
    """All the squares that would flip if player moved here."""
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


def get_available_moves(board, player):
    """A move is legal if the square is empty and it flips something."""
    return [i for i in range(N * N) if board[i] == EMPTY and get_flips(board, i, player)]


def apply_move(board, move, player):
    """Returns a NEW board, the old one is not changed."""
    new = board[:]
    for i in get_flips(board, move, player) + [move]:
        new[i] = player
    return new


def is_game_over(board):
    return not get_available_moves(board, black) and not get_available_moves(board, white)


def check_winner(board):
    """None while the game is going, otherwise black, white or 'Draw'."""
    if not is_game_over(board):
        return None
    blackscore, whitescore = board.count(black), board.count(white)
    if blackscore > whitescore:
        return black
    elif whitescore > blackscore:
        return white
    return 'Draw'


# --- MVC: MODEL ---
class Model:
    def __init__(self):
        self.reset()

    def reset(self):
        self.board = new_board()
        self.turn = black

    def play(self, move):
        if move not in get_available_moves(self.board, self.turn):
            raise ValueError(f"{self.turn} tried an illegal move: {move}")
        self.board = apply_move(self.board, move, self.turn)
        self.turn = opponent(self.turn)

    def pass_if_stuck(self):
        """If the current player has no moves, the turn goes to the other player."""
        if not get_available_moves(self.board, self.turn):
            self.turn = opponent(self.turn)

    def winner(self):
        return check_winner(self.board)
