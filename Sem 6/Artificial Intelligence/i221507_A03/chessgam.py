import numpy as np
import copy
import time

class ChessGame:
    def __init__(self):
        """Initialize the chess game with starting position and game state."""
        # Board representation: 8x8 numpy array
        # Empty squares are represented by '.'
        # Pieces are represented by standard algebraic notation (P, N, B, R, Q, K for white; lowercase for black)
        self.board = self.initialize_board()
        self.current_player = 'white'  # White moves first
        self.game_over = False
        self.move_history = []
        self.white_king_pos = (7, 4)
        self.black_king_pos = (0, 4)
        self.white_castling = {'kingside': True, 'queenside': True}
        self.black_castling = {'kingside': True, 'queenside': True}
        self.en_passant_target = None  # Square where en passant capture is possible
        
    def initialize_board(self):
        """Set up the initial chess board position."""
        board = np.array([
            ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r'],
            ['p', 'p', 'p', 'p', 'p', 'p', 'p', 'p'],
            ['.', '.', '.', '.', '.', '.', '.', '.'],
            ['.', '.', '.', '.', '.', '.', '.', '.'],
            ['.', '.', '.', '.', '.', '.', '.', '.'],
            ['.', '.', '.', '.', '.', '.', '.', '.'],
            ['P', 'P', 'P', 'P', 'P', 'P', 'P', 'P'],
            ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R']
        ])
        return board
    
    def display_board(self):
        """Print the current state of the chess board with coordinates."""
        print("   a b c d e f g h ")
        print(" +-----------------+")
        for i in range(8):
            print(f"{8-i}|", end=" ")
            for j in range(8):
                print(self.board[i][j], end=" ")
            print(f"|{8-i}")
        print(" +-----------------+")
        print("   a b c d e f g h")
        
    def is_valid_position(self, pos):
        """Check if a position is within the bounds of the chess board."""
        row, col = pos
        return 0 <= row < 8 and 0 <= col < 8
    
    def get_piece_color(self, piece):
        """Determine if a piece is white or black."""
        if piece == '.':
            return None
        return 'white' if piece.isupper() else 'black'
    
    def get_all_valid_moves(self, player):
        """Get all valid moves for the current player."""
        moves = []
        for i in range(8):
            for j in range(8):
                piece = self.board[i][j]
                if piece != '.' and self.get_piece_color(piece) == player:
                    piece_moves = self.get_valid_moves_for_piece((i, j))
                    for move in piece_moves:
                        moves.append(((i, j), move))
        return moves
    
    def get_valid_moves_for_piece(self, pos):
        """Get all valid moves for a piece at the given position."""
        row, col = pos
        piece = self.board[row][col]
        moves = []
        
        if piece.lower() == 'p':
            moves = self.get_pawn_moves(pos)
        elif piece.lower() == 'n':
            moves = self.get_knight_moves(pos)
        elif piece.lower() == 'b':
            moves = self.get_bishop_moves(pos)
        elif piece.lower() == 'r':
            moves = self.get_rook_moves(pos)
        elif piece.lower() == 'q':
            moves = self.get_queen_moves(pos)
        elif piece.lower() == 'k':
            moves = self.get_king_moves(pos)
            
        # Filter out moves that would leave the king in check
        valid_moves = []
        for move in moves:
            if not self.would_leave_king_in_check(pos, move):
                valid_moves.append(move)
                
        return valid_moves
    
    def would_leave_king_in_check(self, start_pos, end_pos):
        """Check if a move would leave the king in check."""
        # Make a temporary move
        temp_board = copy.deepcopy(self.board)
        temp_white_king_pos = self.white_king_pos
        temp_black_king_pos = self.black_king_pos
        
        start_row, start_col = start_pos
        end_row, end_col = end_pos
        piece = temp_board[start_row][start_col]
        
        # Update king position if moving the king
        if piece.lower() == 'k':
            if self.get_piece_color(piece) == 'white':
                temp_white_king_pos = end_pos
            else:
                temp_black_king_pos = end_pos
        
        # Perform the move on the temporary board
        temp_board[end_row][end_col] = piece
        temp_board[start_row][start_col] = '.'
        
        # Check if the current player's king is in check after the move
        if self.current_player == 'white':
            return self.is_square_under_attack(temp_white_king_pos, 'black', temp_board)
        else:
            return self.is_square_under_attack(temp_black_king_pos, 'white', temp_board)
    
    def is_square_under_attack(self, pos, by_color, board=None):
        """Check if a square is under attack by the specified color."""
        if board is None:
            board = self.board
            
        row, col = pos
        
        # Check for pawn attacks
        direction = 1 if by_color == 'black' else -1
        for dc in [-1, 1]:
            if 0 <= row + direction < 8 and 0 <= col + dc < 8:
                piece = board[row + direction][col + dc]
                if piece.lower() == 'p' and self.get_piece_color(piece) == by_color:
                    return True
        
        # Knight moves
        knight_moves = [(-2, -1), (-2, 1), (-1, -2), (-1, 2),
                        (1, -2), (1, 2), (2, -1), (2, 1)]
        for dr, dc in knight_moves:
            r, c = row + dr, col + dc
            if 0 <= r < 8 and 0 <= c < 8:
                piece = board[r][c]
                if piece.lower() == 'n' and self.get_piece_color(piece) == by_color:
                    return True
        
        # Bishop/Queen diagonal moves
        for dr, dc in [(-1, -1), (-1, 1), (1, -1), (1, 1)]:
            r, c = row + dr, col + dc
            while 0 <= r < 8 and 0 <= c < 8:
                piece = board[r][c]
                if piece != '.':
                    if (piece.lower() == 'b' or piece.lower() == 'q') and self.get_piece_color(piece) == by_color:
                        return True
                    break
                r += dr
                c += dc
        
        # Rook/Queen straight moves
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            r, c = row + dr, col + dc
            while 0 <= r < 8 and 0 <= c < 8:
                piece = board[r][c]
                if piece != '.':
                    if (piece.lower() == 'r' or piece.lower() == 'q') and self.get_piece_color(piece) == by_color:
                        return True
                    break
                r += dr
                c += dc
        
        # King moves
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                r, c = row + dr, col + dc
                if 0 <= r < 8 and 0 <= c < 8:
                    piece = board[r][c]
                    if piece.lower() == 'k' and self.get_piece_color(piece) == by_color:
                        return True
        
        return False
    
    def get_pawn_moves(self, pos):
        """Get all possible moves for a pawn at the given position."""
        row, col = pos
        piece = self.board[row][col]
        color = self.get_piece_color(piece)
        moves = []
        
        direction = -1 if color == 'white' else 1
        start_row = 6 if color == 'white' else 1
        
        # Forward moves
        if self.is_valid_position((row + direction, col)) and self.board[row + direction][col] == '.':
            moves.append((row + direction, col))
            
            # Double move from starting position
            if row == start_row and self.board[row + 2*direction][col] == '.':
                moves.append((row + 2*direction, col))
        
        # Capture moves
        for dc in [-1, 1]:
            if self.is_valid_position((row + direction, col + dc)):
                target = self.board[row + direction][col + dc]
                if target != '.' and self.get_piece_color(target) != color:
                    moves.append((row + direction, col + dc))
        
        # En passant
        if self.en_passant_target:
            ep_row, ep_col = self.en_passant_target
            if row == ep_row and abs(col - ep_col) == 1:
                moves.append((row + direction, ep_col))
        
        return moves
    
    def get_knight_moves(self, pos):
        """Get all possible moves for a knight at the given position."""
        row, col = pos
        piece = self.board[row][col]
        color = self.get_piece_color(piece)
        moves = []
        
        knight_moves = [(-2, -1), (-2, 1), (-1, -2), (-1, 2),
                        (1, -2), (1, 2), (2, -1), (2, 1)]
        
        for dr, dc in knight_moves:
            r, c = row + dr, col + dc
            if self.is_valid_position((r, c)):
                target = self.board[r][c]
                if target == '.' or self.get_piece_color(target) != color:
                    moves.append((r, c))
        
        return moves
    
    def get_bishop_moves(self, pos):
        """Get all possible moves for a bishop at the given position."""
        return self.get_sliding_moves(pos, [(-1, -1), (-1, 1), (1, -1), (1, 1)])
    
    def get_rook_moves(self, pos):
        """Get all possible moves for a rook at the given position."""
        return self.get_sliding_moves(pos, [(-1, 0), (1, 0), (0, -1), (0, 1)])
    
    def get_queen_moves(self, pos):
        """Get all possible moves for a queen at the given position."""
        return self.get_sliding_moves(pos, [(-1, -1), (-1, 1), (1, -1), (1, 1), 
                                           (-1, 0), (1, 0), (0, -1), (0, 1)])
    
    def get_king_moves(self, pos):
        """Get all possible moves for a king at the given position."""
        row, col = pos
        piece = self.board[row][col]
        color = self.get_piece_color(piece)
        moves = []
        
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                r, c = row + dr, col + dc
                if self.is_valid_position((r, c)):
                    target = self.board[r][c]
                    if target == '.' or self.get_piece_color(target) != color:
                        moves.append((r, c))
        
        # Castling
        if color == 'white' and pos == (7, 4):
            # Kingside
            if (self.white_castling['kingside'] and 
                self.board[7][5] == '.' and self.board[7][6] == '.' and 
                self.board[7][7] == 'R' and not self.is_square_under_attack((7, 5), 'black') and 
                not self.is_square_under_attack((7, 6), 'black')):
                moves.append((7, 6))  # Kingside castle
            # Queenside
            if (self.white_castling['queenside'] and 
                self.board[7][3] == '.' and self.board[7][2] == '.' and self.board[7][1] == '.' and 
                self.board[7][0] == 'R' and not self.is_square_under_attack((7, 3), 'black') and 
                not self.is_square_under_attack((7, 2), 'black')):
                moves.append((7, 2))  # Queenside castle
        elif color == 'black' and pos == (0, 4):
            # Kingside
            if (self.black_castling['kingside'] and 
                self.board[0][5] == '.' and self.board[0][6] == '.' and 
                self.board[0][7] == 'r' and not self.is_square_under_attack((0, 5), 'white') and 
                not self.is_square_under_attack((0, 6), 'white')):
                moves.append((0, 6))  # Kingside castle
            # Queenside
            if (self.black_castling['queenside'] and 
                self.board[0][3] == '.' and self.board[0][2] == '.' and self.board[0][1] == '.' and 
                self.board[0][0] == 'r' and not self.is_square_under_attack((0, 3), 'white') and 
                not self.is_square_under_attack((0, 2), 'white')):
                moves.append((0, 2))  # Queenside castle
        
        return moves
    
    def get_sliding_moves(self, pos, directions):
        """Helper function for sliding pieces (bishop, rook, queen)."""
        row, col = pos
        piece = self.board[row][col]
        color = self.get_piece_color(piece)
        moves = []
        
        for dr, dc in directions:
            r, c = row + dr, col + dc
            while self.is_valid_position((r, c)):
                target = self.board[r][c]
                if target == '.':
                    moves.append((r, c))
                else:
                    if self.get_piece_color(target) != color:
                        moves.append((r, c))
                    break
                r += dr
                c += dc
        
        return moves
    
    def make_move(self, start_pos, end_pos):
        """Execute a move on the chess board."""
        start_row, start_col = start_pos
        end_row, end_col = end_pos
        piece = self.board[start_row][start_col]
        color = self.get_piece_color(piece)
        
        # Check if the move is a castle
        if piece.lower() == 'k' and abs(start_col - end_col) == 2:
            self.execute_castle(start_pos, end_pos)
            self.current_player = 'black' if color == 'white' else 'white'
            return True
        
        # Check if the move is en passant
        if (piece.lower() == 'p' and (end_row, end_col) == self.en_passant_target and 
            abs(start_col - end_col) == 1 and self.board[end_row][end_col] == '.'):
            # Capture the pawn that moved two squares
            captured_pawn_row = start_row
            captured_pawn_col = end_col
            self.board[captured_pawn_row][captured_pawn_col] = '.'
        
        # Check if pawn promotion is needed
        promote = False
        if piece.lower() == 'p' and (end_row == 0 or end_row == 7):
            promote = True
            # For simplicity, we'll always promote to queen
            piece = 'Q' if color == 'white' else 'q'
        
        # Update castling rights if rook or king moves
        if piece.lower() == 'r':
            if color == 'white':
                if start_pos == (7, 0):
                    self.white_castling['queenside'] = False
                elif start_pos == (7, 7):
                    self.white_castling['kingside'] = False
            else:
                if start_pos == (0, 0):
                    self.black_castling['queenside'] = False
                elif start_pos == (0, 7):
                    self.black_castling['kingside'] = False
        elif piece.lower() == 'k':
            if color == 'white':
                self.white_castling['kingside'] = False
                self.white_castling['queenside'] = False
                self.white_king_pos = end_pos
            else:
                self.black_castling['kingside'] = False
                self.black_castling['queenside'] = False
                self.black_king_pos = end_pos
        
        # Check if pawn moves two squares for en passant
        self.en_passant_target = None
        if piece.lower() == 'p' and abs(start_row - end_row) == 2:
            self.en_passant_target = (end_row, end_col)
        
        # Execute the move
        self.board[end_row][end_col] = piece
        self.board[start_row][start_col] = '.'
        
        # Record the move
        move_notation = self.get_move_notation(start_pos, end_pos, promote)
        self.move_history.append(move_notation)
        
        # Switch players
        self.current_player = 'black' if color == 'white' else 'white'
        
        # Check for game over conditions
        self.check_game_over()
        
        return True
    
    def execute_castle(self, start_pos, end_pos):
        """Execute a castling move."""
        start_row, start_col = start_pos
        end_row, end_col = end_pos
        color = self.get_piece_color(self.board[start_row][start_col])
        
        # Move the king
        self.board[end_row][end_col] = self.board[start_row][start_col]
        self.board[start_row][start_col] = '.'
        
        # Update king position
        if color == 'white':
            self.white_king_pos = end_pos
            self.white_castling['kingside'] = False
            self.white_castling['queenside'] = False
        else:
            self.black_king_pos = end_pos
            self.black_castling['kingside'] = False
            self.black_castling['queenside'] = False
        
        # Move the rook
        if end_col == 6:  # Kingside
            self.board[end_row][5] = self.board[end_row][7]
            self.board[end_row][7] = '.'
        elif end_col == 2:  # Queenside
            self.board[end_row][3] = self.board[end_row][0]
            self.board[end_row][0] = '.'
        
        # Record the move
        move_notation = "O-O" if end_col == 6 else "O-O-O"
        self.move_history.append(move_notation)
    
    def get_move_notation(self, start_pos, end_pos, promote=False):
        """Convert a move to standard algebraic notation."""
        start_row, start_col = start_pos
        end_row, end_col = end_pos
        piece = self.board[start_row][start_col]
        
        # Get piece symbol (except for pawns)
        piece_symbol = ''
        if piece.lower() != 'p':
            piece_symbol = piece.upper()
        
        # Get capture indicator
        capture = 'x' if self.board[end_row][end_col] != '.' else ''
        
        # Get destination square
        dest_col = chr(ord('a') + end_col)
        dest_row = str(8 - end_row)
        
        # Promotion
        promotion = ''
        if promote:
            promotion = '=Q'
        
        return f"{piece_symbol}{capture}{dest_col}{dest_row}{promotion}"
    
    def check_game_over(self):
        """Check if the game is over (checkmate or stalemate)."""
        # Check if current player has any valid moves
        valid_moves = self.get_all_valid_moves(self.current_player)
        
        if not valid_moves:
            # Check if king is in check
            king_pos = self.white_king_pos if self.current_player == 'white' else self.black_king_pos
            opponent_color = 'black' if self.current_player == 'white' else 'white'
            
            if self.is_square_under_attack(king_pos, opponent_color):
                # Checkmate
                self.game_over = True
                winner = 'black' if self.current_player == 'white' else 'white'
                print(f"Checkmate! {winner.capitalize()} wins!")
            else:
                # Stalemate
                self.game_over = True
                print("Stalemate! The game is a draw.")
    
    def is_in_check(self, color):
        """Check if the specified color's king is in check."""
        king_pos = self.white_king_pos if color == 'white' else self.black_king_pos
        opponent_color = 'black' if color == 'white' else 'white'
        return self.is_square_under_attack(king_pos, opponent_color)

class ChessAI:
    def __init__(self, game, color):
        """Initialize the chess AI with the game state and color."""
        self.game = game
        self.color = color
        self.piece_values = {
            'p': 1, 'n': 3, 'b': 3, 'r': 5, 'q': 9, 'k': 100
        }
    
    def evaluate_board(self, board):
        """Evaluate the current board position."""
        score = 0
        
        # Material score
        for i in range(8):
            for j in range(8):
                piece = board[i][j]
                if piece != '.':
                    value = self.piece_values[piece.lower()]
                    if self.game.get_piece_color(piece) == self.color:
                        score += value
                    else:
                        score -= value
        
        # TODO: Add more evaluation factors (positional, mobility, king safety, etc.)
        
        return score
    
    def get_best_move(self, depth=3):
        """Find the best move using minimax with alpha-beta pruning."""
        best_move = None
        best_value = -float('inf')
        alpha = -float('inf')
        beta = float('inf')
        
        valid_moves = self.game.get_all_valid_moves(self.color)
        
        for move in valid_moves:
            start_pos, end_pos = move
            
            # Make a copy of the game state to simulate the move
            temp_game = copy.deepcopy(self.game)
            temp_game.make_move(start_pos, end_pos)
            
            # Evaluate the move
            move_value = self.minimax(temp_game, depth-1, alpha, beta, False)
            
            if move_value > best_value:
                best_value = move_value
                best_move = move
            
            alpha = max(alpha, best_value)
            if beta <= alpha:
                break
        
        return best_move
    
    def minimax(self, game, depth, alpha, beta, maximizing_player):
        """Minimax algorithm with alpha-beta pruning."""
        if depth == 0 or game.game_over:
            return self.evaluate_board(game.board)
        
        if maximizing_player:
            max_eval = -float('inf')
            valid_moves = game.get_all_valid_moves(self.color)
            
            for move in valid_moves:
                start_pos, end_pos = move
                temp_game = copy.deepcopy(game)
                temp_game.make_move(start_pos, end_pos)
                
                eval = self.minimax(temp_game, depth-1, alpha, beta, False)
                max_eval = max(max_eval, eval)
                alpha = max(alpha, eval)
                
                if beta <= alpha:
                    break
            
            return max_eval
        else:
            min_eval = float('inf')
            opponent_color = 'black' if self.color == 'white' else 'white'
            valid_moves = game.get_all_valid_moves(opponent_color)
            
            for move in valid_moves:
                start_pos, end_pos = move
                temp_game = copy.deepcopy(game)
                temp_game.make_move(start_pos, end_pos)
                
                eval = self.minimax(temp_game, depth-1, alpha, beta, True)
                min_eval = min(min_eval, eval)
                beta = min(beta, eval)
                
                if beta <= alpha:
                    break
            
            return min_eval

def play_chess():
    """Main function to play the chess game."""
    print("Welcome to Chess!")
    print("You are playing as white. The computer is black.")
    print("Enter moves in the format 'e2 e4' (from to).")
    print("Castling is entered as 'e1 g1' (kingside) or 'e1 c1' (queenside).")
    print("Type 'quit' to exit the game.\n")
    
    game = ChessGame()
    ai = ChessAI(game, 'black')
    
    while not game.game_over:
        game.display_board()
        
        if game.current_player == 'white':
            # Human player's turn
            while True:
                move_input = input("Your move (from to): ").strip().lower()
                
                if move_input == 'quit':
                    print("Game ended by user.")
                    return
                
                try:
                    from_pos, to_pos = move_input.split()
                    start_col = ord(from_pos[0]) - ord('a')
                    start_row = 8 - int(from_pos[1])
                    end_col = ord(to_pos[0]) - ord('a')
                    end_row = 8 - int(to_pos[1])
                    
                    start_pos = (start_row, start_col)
                    end_pos = (end_row, end_col)
                    
                    # Validate the move
                    valid_moves = game.get_valid_moves_for_piece(start_pos)
                    if end_pos in valid_moves:
                        game.make_move(start_pos, end_pos)
                        break
                    else:
                        print("Invalid move. Try again.")
                except:
                    print("Invalid input format. Please enter moves like 'e2 e4'.")
        else:
            # AI's turn
            print("Computer is thinking...")
            start_time = time.time()
            start_pos, end_pos = ai.get_best_move(depth=3)
            move_time = time.time() - start_time
            
            move_notation = game.get_move_notation(start_pos, end_pos)
            print(f"Computer moves: {move_notation} (thought for {move_time:.1f}s)")
            game.make_move(start_pos, end_pos)
    
    # Display final board and move history
    print("\nFinal board:")
    game.display_board()
    print("\nMove history:")
    for i, move in enumerate(game.move_history):
        print(f"{i+1}. {move}")

if __name__ == "__main__":
    play_chess()