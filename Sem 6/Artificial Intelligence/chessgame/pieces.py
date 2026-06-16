# Piece classes and their move logic (simple placeholder version)

class Piece:
    def __init__(self, color):
        self.color = color

    def valid_moves(self, x, y, board):
        # Placeholder: actual logic per piece should go here
        return []

class King(Piece):
    symbol = '♚'

class Queen(Piece):
    symbol = '♛'

class Rook(Piece):
    symbol = '♜'

class Bishop(Piece):
    symbol = '♝'

class Knight(Piece):
    symbol = '♞'

class Pawn(Piece):
    symbol = '♟'

    def valid_moves(self, x, y, board):
        # Simplified pawn logic (forward move only, no captures or en passant)
        direction = -1 if self.color == 'white' else 1
        moves = []
        if 0 <= x + direction < 8 and board[x + direction][y] is None:
            moves.append((x + direction, y))
        return moves
