import asyncio
import sys
import pygame
import othello
import bot1
import bot2
from othello import *
from draw import *

black_bot = bot1
white_bot = bot2

# --- MVC: CONTROLLER (turns input into model updates, then asks the view to draw) ---
async def play_game():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("othello minimax ;p")
    font = pygame.font.SysFont("segoeui", 26, bold=True)
    clock = pygame.time.Clock()

    model = Model()
    view = View(screen, font)
    black_name = black_bot.__name__
    white_name = white_bot.__name__ if white_bot else "human"
    game_over = False
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                model.reset()
                game_over = False

            if event.type == pygame.MOUSEBUTTONDOWN and not game_over and not white_bot and model.turn == HUMAN:
                mx, my = event.pos
                if my < BOARD_SIZE:
                    move = (my // SQUARE_SIZE) * N + (mx // SQUARE_SIZE)
                    if move in get_available_moves(model.board, None, HUMAN):
                        model.play(move, HUMAN)
        score = f"{black_name} (red) score: {othello.blackscore} | {white_name} (blue) score: {othello.whitescore}"
        winner = model.winner()
        if winner == 'Draw':
            game_over = True
            status_msg = "It's a Draw! Press 'R' to restart"
        elif winner == AI:
            game_over = True
            status_msg = f"{black_name} Wins! Press 'R' to restart"
        elif winner == HUMAN:
            game_over = True
            status_msg = f"{white_name} Wins! Press 'R' to restart"
        else:
            status_msg = score
                    # if available is not None and move in available:
                    #     board[move] = HUMAN
                    #     winner = check_winner(board)

                    #     if winner is not None:
                    #         game_over = True
                    #         status_msg = "It's a Draw! Press 'R' to restart" if winner == 'Draw' else f"{winner} Wins! Press 'R' to restart"
                    #     else:
                    #         draw_board(screen, board, game_over)
                    #         draw_status(screen, font, "AI is thinking...")
                    #         pygame.display.flip()

                    #         ai_move = get_best_move(board)
                    #         if ai_move is not None:
                    #             board[ai_move] = AI

                    #         winner = check_winner(board)
                    #         if winner is not None:
                    #             game_over = True
                    #             status_msg = "It's a Draw! Press 'R' to restart" if winner == 'Draw' else f"{winner} Wins! Press 'R' to restart"
                    #         else:
                    #             status_msg = "Your Turn (X) - Click a square"

        view.render(model, game_over or white_bot, status_msg)

        if winner is None:
            if not get_available_moves(model.board, None, model.turn):
                model.turn = opponent(model.turn)
            elif model.turn == AI:
                model.play(black_bot.get_best_move(model.board, AI), AI)
                await asyncio.sleep(0.3)
            elif white_bot:
                model.play(white_bot.get_best_move(model.board, HUMAN), HUMAN)
                await asyncio.sleep(0.3)

        clock.tick(60)
        await asyncio.sleep(0)

if __name__ == "__main__":

    # Student Lab Checklist Step 1 Test:
    # print(check_winner(['X', 'X', 'X', ' ', ' ', ' ', ' ', ' ', ' ']))
    asyncio.run(play_game())
