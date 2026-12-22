# bot1.py - your minimax bot. It can play either color.
import math
from othello import apply_move, corners, get_available_moves, is_game_over, opponent

DEPTH = 2  # how many moves to look ahead after its own move


def evaluate(board, me):
    them = opponent(me)
    score = board.count(me) - board.count(them)
    for i in corners:
        if board[i] == me:
            score += 25
        elif board[i] == them:
            score -= 25
    return score


def minimax(board, depth, is_maximizing, me):
    if is_game_over(board):
        # x1000 so a real win or loss always beats an evaluate() guess
        return (board.count(me) - board.count(opponent(me))) * 1000
    if depth == 0:
        return evaluate(board, me)

    player = me if is_maximizing else opponent(me)
    moves = get_available_moves(board, player)
    if not moves:
        return minimax(board, depth - 1, not is_maximizing, me)

    scores = [minimax(apply_move(board, move, player), depth - 1, not is_maximizing, me)
              for move in moves]
    return max(scores) if is_maximizing else min(scores)


def get_best_move(board, player):
    best_score = -math.inf
    best_move = None
    for move in get_available_moves(board, player):
        score = minimax(apply_move(board, move, player), DEPTH, False, player)
        if score > best_score:
            best_score = score
            best_move = move
    return best_move
