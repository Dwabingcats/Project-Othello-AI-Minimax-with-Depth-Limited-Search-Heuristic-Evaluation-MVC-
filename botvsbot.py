import random
import bot1
import bot2
from othello import *

def play_match(black_bot, white_bot):
    model = Model()
    for i in range(4):
        model.play(random.choice(get_available_moves(model.board, None, model.turn)), model.turn)
    while model.winner() is None:
        if not get_available_moves(model.board, None, model.turn):
            model.turn = opponent(model.turn)
        elif model.turn == black:
            model.play(black_bot.get_best_move(model.board, black), black)
        else:
            model.play(white_bot.get_best_move(model.board, white), white)
    return model.winner()

if __name__ == "__main__":
    wins1 = 0
    wins2 = 0
    draws = 0
    for i in range(20):
        if i % 2 == 0:
            winner = play_match(bot1, bot2)
            bot1_color = black
        else:
            winner = play_match(bot2, bot1)
            bot1_color = white
        if winner == 'Draw':
            draws += 1
        elif winner == bot1_color:
            wins1 += 1
        else:
            wins2 += 1
    print(f"bot1: {wins1} wins, bot2: {wins2} wins, draws: {draws}")
