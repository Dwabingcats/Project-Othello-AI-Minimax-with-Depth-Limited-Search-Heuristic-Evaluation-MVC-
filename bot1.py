import math
from othello import *

def evaluate(board, AI):
    HUMAN = opponent(AI)
    score = board.count(AI) - board.count(HUMAN)
    for i in corners:
        if board[i] == AI:
            score += 25
        elif board[i] == HUMAN:
            score -= 25
    return score

def minimax(board, depth, is_maximizing, AI):
    HUMAN = opponent(AI)
    # TODO 3: Base Case (Terminal State)
    # Call check_winner(board).
    # - If result == AI: return 1
    # - If result == HUMAN: return -1
    # - If result == 'Draw': return 0
    if is_game_over(board):
        return board.count(AI) - board.count(HUMAN)
    if depth == 0:
        return evaluate(board, AI)

    player = AI if is_maximizing else HUMAN
    moves = get_available_moves(board, None, player)
    if not moves:
        return minimax(board, depth - 1, not is_maximizing, AI)

    scores = []
    for move in get_available_moves(board, None, AI if is_maximizing else HUMAN):
        new_board_state = apply_move(board, move, AI if is_maximizing else HUMAN)
        scores.append(minimax(new_board_state, depth - 1, not is_maximizing, AI))

    if is_maximizing:
        return max(scores)
    else:
        return min(scores)

def get_best_move(board, AI):
    best_score = -math.inf
    best_move = None
    for move in get_available_moves(board, None, AI):
        score = minimax(apply_move(board, move, AI), 2, False, AI)
        if score > best_score:
            best_score = score
            best_move = move
    return best_move
