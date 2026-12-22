# draw.py - all the drawing. It reads the model but never changes it.
import pygame
from othello import N, black, get_available_moves, white

WIDTH, HEIGHT = 600, 680
BOARD_SIZE = 600
SQUARE_SIZE = BOARD_SIZE // N

BG_COLOR = (28, 28, 36)
GRID_COLOR = (65, 68, 82)
black_COLOR = (235, 87, 87)
white_COLOR = (86, 204, 242)
TEXT_COLOR = (240, 240, 245)
LINE_WIDTH = 3


def square_center(i):
    row, col = i // N, i % N
    return col * SQUARE_SIZE + SQUARE_SIZE // 2, row * SQUARE_SIZE + SQUARE_SIZE // 2


# --- MVC: VIEW ---
class View:
    def __init__(self, screen, font):
        self.screen = screen
        self.font = font

    def render(self, model, status_msg, show_hints):
        self.draw_board(model, show_hints)
        self.draw_status(status_msg)
        pygame.display.flip()

    def draw_board(self, model, show_hints):
        self.screen.fill(BG_COLOR)
        for i in range(1, N):
            p = i * SQUARE_SIZE
            pygame.draw.line(self.screen, GRID_COLOR, (20, p), (BOARD_SIZE - 20, p), LINE_WIDTH)
            pygame.draw.line(self.screen, GRID_COLOR, (p, 20), (p, BOARD_SIZE - 20), LINE_WIDTH)

        for i, mark in enumerate(model.board):
            if mark == black:
                pygame.draw.circle(self.screen, black_COLOR, square_center(i), 28)
            elif mark == white:
                pygame.draw.circle(self.screen, white_COLOR, square_center(i), 28)

        if show_hints:
            for i in get_available_moves(model.board, model.turn):
                pygame.draw.circle(self.screen, TEXT_COLOR, square_center(i), 5)

    def draw_status(self, message):
        pygame.draw.rect(self.screen, (20, 20, 26), (0, BOARD_SIZE, WIDTH, HEIGHT - BOARD_SIZE))
        text = self.font.render(message, True, TEXT_COLOR)
        self.screen.blit(text, text.get_rect(center=(WIDTH // 2, (BOARD_SIZE + HEIGHT) // 2)))
