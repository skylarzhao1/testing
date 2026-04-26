"""A simple command-line Tic-Tac-Toe game for two players."""


def create_board() -> list[str]:
    """Create and return an empty 3x3 board represented as a flat list."""
    return [" " for _ in range(9)]


def display_board(board: list[str]) -> None:
    """Print the board in a human-friendly 3x3 layout."""
    print("\n")
    for row in range(3):
        start = row * 3
        print(f" {board[start]} | {board[start + 1]} | {board[start + 2]} ")
        if row < 2:
            print("---+---+---")
    print("\n")


def is_winner(board: list[str], player: str) -> bool:
    """Return True if player has any winning combination on the board."""
    winning_positions = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    ]
    return any(board[a] == board[b] == board[c] == player for a, b, c in winning_positions)


def is_draw(board: list[str]) -> bool:
    """Return True if the board has no empty cells left."""
    return all(cell != " " for cell in board)


def get_move(board: list[str], player: str) -> int:
    """Prompt player for a valid move and return it as a board index."""
    while True:
        move = input(f"Player {player}, choose a position (1-9): ").strip()
        if not move.isdigit():
            print("Invalid input. Please enter a number between 1 and 9.")
            continue

        position = int(move)
        if not 1 <= position <= 9:
            print("Position out of range. Please choose 1-9.")
            continue

        index = position - 1
        if board[index] != " ":
            print("That position is already taken. Try another one.")
            continue

        return index


def play_game() -> None:
    """Run the Tic-Tac-Toe game loop for two human players."""
    board = create_board()
    current_player = "X"

    print("Welcome to Tic-Tac-Toe!")
    print("Board positions are numbered from 1 to 9:")
    print(" 1 | 2 | 3 ")
    print("---+---+---")
    print(" 4 | 5 | 6 ")
    print("---+---+---")
    print(" 7 | 8 | 9 ")

    while True:
        display_board(board)
        move_index = get_move(board, current_player)
        board[move_index] = current_player

        if is_winner(board, current_player):
            display_board(board)
            print(f"Player {current_player} wins!")
            break

        if is_draw(board):
            display_board(board)
            print("It's a draw!")
            break

        current_player = "O" if current_player == "X" else "X"


if __name__ == "__main__":
    play_game()
