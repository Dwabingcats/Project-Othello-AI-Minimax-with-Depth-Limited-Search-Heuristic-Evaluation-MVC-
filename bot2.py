from othello import *

def get_best_move(board, player):
    best_score = -1
    best_move = None
    for move in get_available_moves(board, None, player):
        score = len(get_flips(board, move, player))
        if score > best_score:
            best_score = score
            best_move = move
    return best_move
