# main.py - run this to watch or play a game:  python main.py
import asyncio
import pygame

import bot1
import bot2
from othello import Model, N, black, get_available_moves, white
from draw import BOARD_SIZE, HEIGHT, SQUARE_SIZE, WIDTH, View

HUMAN = None

# ---- PICK WHO PLAYS HERE (a bot file, or HUMAN) ----
PLAYERS = {
    black: bot1,  # red, goes first
    white: bot2,   # blue
}
BOT_DELAY = 500  # milliseconds between bot moves, so you can watch


def name(player):
    bot = PLAYERS[player]
    return "human" if bot is HUMAN else bot.__name__


def get_status(model):
    winner = model.winner()
    if winner == 'Draw':
        return "It's a Draw! Press 'R' to restart"
    if winner is not None:
        return f"{name(winner)} Wins! Press 'R' to restart"
    return (f"{name(black)} (red): {model.board.count(black)} | "
            f"{name(white)} (blue): {model.board.count(white)}")


# --- MVC: CONTROLLER ---
async def play_game():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("othello minimax ;p")
    font = pygame.font.SysFont("segoeui", 24, bold=True)
    clock = pygame.time.Clock()

    model = Model()
    view = View(screen, font)
    last_move_time = pygame.time.get_ticks()
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                model.reset()
                last_move_time = pygame.time.get_ticks()

            elif event.type == pygame.MOUSEBUTTONDOWN and PLAYERS[model.turn] is HUMAN:
                mx, my = event.pos
                if my < BOARD_SIZE:
                    move = (my // SQUARE_SIZE) * N + (mx // SQUARE_SIZE)
                    if move in get_available_moves(model.board, model.turn):
                        model.play(move)
                        last_move_time = pygame.time.get_ticks()

        if model.winner() is None:
            model.pass_if_stuck()
            bot = PLAYERS[model.turn]
            if bot is not HUMAN and pygame.time.get_ticks() - last_move_time >= BOT_DELAY:
                model.play(bot.get_best_move(model.board[:], model.turn))
                last_move_time = pygame.time.get_ticks()

        view.render(model, get_status(model), show_hints=PLAYERS[model.turn] is HUMAN)
        clock.tick(60)
        await asyncio.sleep(0)

    pygame.quit()


if __name__ == "__main__":
    asyncio.run(play_game())
