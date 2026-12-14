import asyncio
import math
import sys
import pygame

# --- Game Constants ---
black = 'B'
white = 'W'

AI = 'B'
HUMAN = 'W'
EMPTY = ' '

blackscore = 0
whitescore = 0
# --- Pygame Visual Constants ---
WIDTH, HEIGHT = 600, 680
BOARD_SIZE = 600
N = 8
SQUARE_SIZE = BOARD_SIZE // N
directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
corners = [0, 7, 56, 63]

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
# STUDENT LAB SECTION (Complete TODOs 1 - 5)
# ==========================================

# def get_available_moves(board):
#     # TODO 1: Return a list of all indices (0-8) where board[i] is EMPTY.
#     # Example: [0, 2, 5, 8]
#     return [i for i in range(9) if board[i] == EMPTY]

def new_board():
    board = [EMPTY] * 64
    board[27] = board[36] = white
    board[28] = board[35] = black
    return board

def opponent(player):
    return black if player == white else white

def get_available_moves(board, move, player):
    moves = []
    for i in range(N):
        for j in range(N):
            if board[i * N + j] == EMPTY:
                for di, dj in directions:
                    x, y = i + di, j + dj
                    found_opponent = False
                    while 0 <= x < N and 0 <= y < N:
                        if board[x * N + y] == opponent(player):
                            found_opponent = True
                        elif board[x * N + y] == player and found_opponent:
                            moves.append(i * N + j)
                            break
                        else:
                            break
                        x += di
                        y += dj
    return moves

def check_winner(board):
    if blackscore > whitescore:
        return black
    elif whitescore > blackscore:
        return white
    else:
        return 'Draw'

def evaluate(board):
    score = board.count(AI) - board.count(HUMAN)
    for i in corners:
        if board[i] == AI:
            score += 25
        elif board[i] == HUMAN:
            score -= 25
    return score

def minimax(board, depth, is_maximizing):
    # TODO 3: Base Case (Terminal State)
    # Call check_winner(board).
    # - If result == AI: return 1
    # - If result == HUMAN: return -1
    # - If result == 'Draw': return 0
    if is_game_over(board):
        return (board.count(AI) - board.count(HUMAN)) * (1 if check_winner(board) == AI else -1)
    if depth == 0:
        return evaluate(board)

    player = AI if is_maximizing else HUMAN
    moves = get_available_moves(board, None, player)
    if not moves:
        return minimax(board, depth - 1, not is_maximizing)

    scores = []
    for move in get_available_moves(board, None, AI if is_maximizing else HUMAN):
        new_board_state = apply_move(board, move, AI if is_maximizing else HUMAN)
        scores.append(minimax(new_board_state, depth - 1, not is_maximizing))

    if is_maximizing:
        return max(scores)
    else:
        return min(scores)

def get_best_move(board):
    best_score = -math.inf
    best_move = None
    for move in get_available_moves(board, None, AI):
        score = minimax(apply_move(board, move, AI), 2, False)
        if score > best_score:
            best_score = score
            best_move = move
    return best_move

def apply_move(board, move, player):
    new = board[:]
    for i in get_flips(board, move, player) + [move]:
        new[i] = player
    return new

# --- MVC: MODEL (holds the game state; uses the rule functions above) ---
class Model:
    def __init__(self):
        self.reset()

    def reset(self):
        self.board = new_board()
        self.turn = black

    def play(self, move, player):
        self.board = apply_move(self.board, move, player)
        self.turn = opponent(player)

    def winner(self):
        return check_winner(self.board)

# ==========================================
# PYGAME UI & GAME LOOP (Do Not Modify)
# ==========================================

def is_game_over(board):
    return not get_available_moves(board, None, AI) and not get_available_moves(board, None, HUMAN)

def check_winner(board):
    global blackscore, whitescore
    blackscore = board.count(AI)
    whitescore = board.count(HUMAN)
    if not is_game_over(board):
        return None
    if blackscore > whitescore:
        return AI
    elif whitescore > blackscore:
        return HUMAN
    else:
        return 'Draw'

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

def get_flips(board, move, player):
    flips = []
    for di, dj in directions:
        x, y = move // N + di, move % N + dj
        temp_flips = []
        while 0 <= x < N and 0 <= y < N:
            idx = x * N + y
            if board[idx] == opponent(player):
                temp_flips.append(idx)
            elif board[idx] == player:
                flips.extend(temp_flips)
                break
            else:
                break
            x += di
            y += dj
    return flips

def get_available_moves(board, move, player):
    moves = []
    for i in range(N):
        for j in range(N):
            if board[i * N + j] == EMPTY:
                for di, dj in directions:
                    x, y = i + di, j + dj
                    found_opponent = False
                    while 0 <= x < N and 0 <= y < N:
                        if board[x * N + y] == opponent(player):
                            found_opponent = True
                        elif board[x * N + y] == player and found_opponent:
                            moves.append(i * N + j)
                            break
                        else:
                            break
                        x += di
                        y += dj
    return moves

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

# --- MVC: CONTROLLER (turns input into model updates, then asks the view to draw) ---
async def play_game():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("othello minimax ;p")
    font = pygame.font.SysFont("segoeui", 26, bold=True)
    clock = pygame.time.Clock()

    model = Model()
    view = View(screen, font)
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

            if event.type == pygame.MOUSEBUTTONDOWN and not game_over:
                mx, my = event.pos
                if my < BOARD_SIZE:
                    move = (my // SQUARE_SIZE) * N + (mx // SQUARE_SIZE)
                    if move in get_available_moves(model.board, None, HUMAN):
                        model.play(move, HUMAN)
        score = f"ai (red) score: {blackscore} | human (blue) score: {whitescore}"
        winner = model.winner()
        if winner == 'Draw':
            game_over = True
            status_msg = "It's a Draw! Press 'R' to restart"
        elif winner == AI:
            game_over = True
            status_msg = "ai Wins! Press 'R' to restart"
        elif winner == HUMAN:
            game_over = True
            status_msg = "human Wins! Press 'R' to restart"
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

        view.render(model, game_over, status_msg)

        if winner is None:
            if not get_available_moves(model.board, None, model.turn):
                model.turn = opponent(model.turn)
            elif model.turn == AI:
                model.play(get_best_move(model.board), AI)

        clock.tick(60)
        await asyncio.sleep(0)

if __name__ == "__main__":

    # Student Lab Checklist Step 1 Test:
    # print(check_winner(['X', 'X', 'X', ' ', ' ', ' ', ' ', ' ', ' ']))
    asyncio.run(play_game())