import pygame
from othello import *

# --- Pygame Visual Constants ---
WIDTH, HEIGHT = 600, 680
BOARD_SIZE = 600
SQUARE_SIZE = BOARD_SIZE // N

BG_COLOR = (28, 28, 36)
GRID_COLOR = (65, 68, 82)
#HOVER_COLOR = (40, 42, 54)
black_COLOR = (235, 87, 87)
white_COLOR = (86, 204, 242)
#WIN_LINE_COLOR = (242, 201, 76)
TEXT_COLOR = (240, 240, 245)

LINE_WIDTH = 3
# CIRCLE_RADIUS = SQUARE_SIZE // 3
# CIRCLE_WIDTH = 14
# CROSS_WIDTH = 18
# SPACE = SQUARE_SIZE // 4

# ==========================================
# PYGAME UI & GAME LOOP (Do Not Modify)
# ==========================================

def draw_board(screen, board, game_over):
    screen.fill(BG_COLOR)

    for i in range(1, N):
        p=i*SQUARE_SIZE
        pygame.draw.line(screen, GRID_COLOR, (20, i * SQUARE_SIZE), (BOARD_SIZE - 20, i * SQUARE_SIZE), LINE_WIDTH)
        pygame.draw.line(screen, GRID_COLOR, (i * SQUARE_SIZE, 20), (i * SQUARE_SIZE, BOARD_SIZE - 20), LINE_WIDTH)

    for i, mark in enumerate(board):
        row, col = i // N, i % N
        cx, cy = col * SQUARE_SIZE + SQUARE_SIZE // 2, row * SQUARE_SIZE + SQUARE_SIZE // 2
        if mark == black:
            pygame.draw.circle(screen, black_COLOR, (cx, cy), 28)
        elif mark == white:
            pygame.draw.circle(screen, white_COLOR, (cx, cy), 28)
        elif mark == white:
            pygame.draw.circle(screen, white_COLOR, (cx, cy), 28)
        elif not game_over and get_flips(board, i, HUMAN):
            pygame.draw.circle(screen, TEXT_COLOR, (cx, cy), 5)

    # # Hover highlight
    # if not game_over:
    #     mx, my = pygame.mouse.get_pos()
    #     if my < BOARD_SIZE:
    #         col, row = mx // SQUARE_SIZE, my // SQUARE_SIZE
    #         idx = row * 3 + col
    #         if 0 <= idx < 9 and board[idx] == EMPTY:
    #             rect = pygame.Rect(col * SQUARE_SIZE + 12, row * SQUARE_SIZE + 12, SQUARE_SIZE - 24, SQUARE_SIZE - 24)
    #             pygame.draw.rect(screen, HOVER_COLOR, rect, border_radius=12)

    # # Grid lines

    # # X and O pieces

    # # Winning strike-through line
    # if game_over:
    #     line = get_win_line_coords(board)
    #     if line:
    #         start_idx, end_idx = line
    #         p1 = ((start_idx % 3) * SQUARE_SIZE + SQUARE_SIZE // 2, (start_idx // 3) * SQUARE_SIZE + SQUARE_SIZE // 2)
    #         p2 = ((end_idx % 3) * SQUARE_SIZE + SQUARE_SIZE // 2, (end_idx // 3) * SQUARE_SIZE + SQUARE_SIZE // 2)
    #         pygame.draw.line(screen, WIN_LINE_COLOR, p1, p2, 12)

def draw_status(screen, font, message):
    pygame.draw.rect(screen, (20, 20, 26), (0, BOARD_SIZE, WIDTH, HEIGHT - BOARD_SIZE))
    text = font.render(message, True, TEXT_COLOR)
    screen.blit(text, text.get_rect(center=(WIDTH // 2, BOARD_SIZE + (HEIGHT - BOARD_SIZE) // 2)))

# --- MVC: VIEW (only reads the model and draws it) ---
class View:
    def __init__(self, screen, font):
        self.screen = screen
        self.font = font

    def render(self, model, game_over, status_msg):
        draw_board(self.screen, model.board, game_over)
        draw_status(self.screen, self.font, status_msg)
        pygame.display.flip()
