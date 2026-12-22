# bot2.py - a simple opponent: always takes the move that flips the most.
# Copy this file to start a new bot. The only thing a bot needs is
# get_best_move(board, player), which returns one of the available moves.
from othello import get_available_moves, get_flips


def get_best_move(board, player):
    moves = get_available_moves(board, player)
    return max(moves, key=lambda move: len(get_flips(board, move, player)))
