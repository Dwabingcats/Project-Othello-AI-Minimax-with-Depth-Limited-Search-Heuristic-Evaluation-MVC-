# botvsbot.py - plays many bot vs bot games with no window:  python botvsbot.py
import random

import bot1
import bot2
from othello import Model, black, get_available_moves, white

BOT_1 = bot1
BOT_2 = bot2
OPENINGS = 10      # each opening is played twice, so both bots get to go first
RANDOM_MOVES = 4   # random moves at the start, otherwise every game is identical


def random_opening():
    model = Model()
    for _ in range(RANDOM_MOVES):
        model.play(random.choice(get_available_moves(model.board, model.turn)))
    return model.board, model.turn


def play_match(black_bot, white_bot, board, turn):
    model = Model()
    model.board, model.turn = board[:], turn
    bots = {black: black_bot, white: white_bot}
    while model.winner() is None:
        model.pass_if_stuck()
        model.play(bots[model.turn].get_best_move(model.board[:], model.turn))
    return model.winner()


def main():
    wins = [0, 0]
    draws = 0
    for _ in range(OPENINGS):
        board, turn = random_opening()
        for bot_1_color in (black, white):
            if bot_1_color == black:
                winner = play_match(BOT_1, BOT_2, board, turn)
            else:
                winner = play_match(BOT_2, BOT_1, board, turn)
            if winner == 'Draw':
                draws += 1
            elif winner == bot_1_color:
                wins[0] += 1
            else:
                wins[1] += 1
    print(f"{BOT_1.__name__}: {wins[0]} wins")
    print(f"{BOT_2.__name__}: {wins[1]} wins")
    print(f"draws: {draws}")


if __name__ == "__main__":
    main()
