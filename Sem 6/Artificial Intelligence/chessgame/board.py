# Responsible for setting up and updating the chessboard

from pieces import *

class Board:
    def __init__(self):
        self.grid = self.create_starting_board()

    def create_starting_board(self):
        # Simple 8x8 board with initial piece positions
        board = [[None for _ in range(8)] for _ in range(8)]

        # Setup pawns
        for i in range(8):
            board[1][i] = Pawn('black')
            board[6][i] = Pawn('white')

        # Setup other pieces
        placement = [Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook]
        for i, piece in enumerate(placement):
            board[0][i] = piece('black')
            board[7][i] = piece('white')

        return board

    def move_piece(self, from_pos, to_pos):
        fx, fy = from_pos
        tx, ty = to_pos
        piece = self.grid[fx][fy]
        self.grid[tx][ty] = piece
        self.grid[fx][fy] = None

    def get_piece(self, x, y):
        return self.grid[x][y]

    def print_board(self):
        print("  a b c d e f g h")
        for i in range(8):
            row = f"{8 - i} "
            for j in range(8):
                piece = self.grid[i][j]
                if piece:
                    row += piece.symbol + " "
                else:
                    row += ". "
            print(row + f"{8 - i}")
        print("  a b c d e f g h\n")
