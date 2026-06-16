# Human-friendly Chess Game with AI (Min-Max + Alpha-Beta Pruning)
# Author: [Your Name]

from board import Board
from ai import minimax
from utils import algebraic_to_index
import copy

def main():
    board = Board()
    current_turn = 'white'

    print("\nWelcome to Terminal Chess! You vs AI 🤖")
    print("Enter moves like 'e2e4' (from-to), or type 'exit' to quit.\n")

    while True:
        board.print_board()

        if current_turn == 'white':
            move_input = input("Your move (white): ").strip().lower()
            if move_input == "exit":
                print("Thanks for playing!\n")
                break

            if len(move_input) != 4:
                print("Invalid input format. Try again (e.g., e2e4).")
                continue

            src = algebraic_to_index(move_input[:2])
            dst = algebraic_to_index(move_input[2:])

            if not src or not dst:
                print("Invalid square coordinates. Try again.")
                continue

            piece = board.get_piece(*src)
            if not piece or piece.color != 'white':
                print("No valid white piece at source square.")
                continue

            valid = piece.valid_moves(*src, board.grid)
            if dst not in valid:
                print("Invalid move for that piece.")
                continue

            board.move_piece(src, dst)
            current_turn = 'black'
        else:
            print("AI is thinking... 🤖")
            _, best_move = minimax(copy.deepcopy(board), 2, float('-inf'), float('inf'), True)

            if best_move:
                board.move_piece(*best_move)
                print(f"AI moved from {best_move[0]} to {best_move[1]}")
            else:
                print("AI has no legal moves. Stalemate or checkmate.")
                break

            current_turn = 'white'

if __name__ == "__main__":
    main()
