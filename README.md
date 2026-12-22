# Othello: bot vs bot

    pip install pygame
    python main.py     # watch or play one game (R restarts)
    python botvsbot.py    # play 20 bot vs bot games and count the wins

| File | What it does |
| --- | --- |
| `othello.py` | the rules and the game state |
| `bot1.py` | bot that looks ahead with minimax |
| `bot2.py` | bot that flips the most pieces it can |
| `draw.py` | drawing |
| `main.py` | the pygame window; pick the bots at the top |
| `botvsbot.py` | many games with no window |

## Adding a bot

Make a new file, such as `bot3.py`, with this function:

    def get_best_move(board, player):
        # board: list of 64 squares, each 'B', 'W' or ' '
        # player: the color you are playing, 'B' or 'W'
        # return: the index (0-63) of a legal move

Then import it in `main.py` and set `black_bot` or `white_bot` to it.
Set `white_bot = None` to play as blue yourself.
