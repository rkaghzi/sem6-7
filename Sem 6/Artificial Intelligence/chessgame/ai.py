# Min-Max AI with Alpha-Beta pruning (simplified)
import copy

def evaluate_board(board):
    # Dummy heuristic: counts material value only
    piece_values = {'♚': 1000, '♛': 9, '♜': 5, '♝': 3, '♞': 3, '♟': 1}
    score = 0
    for row in board:
        for piece in row:
            if piece:
                value = piece_values.get(piece.symbol, 0)
                score += value if piece.color == 'black' else -value
    return score

def get_all_moves(board, color):
    moves = []
    for i in range(8):
        for j in range(8):
            piece = board[i][j]
            if piece and piece.color == color:
                for move in piece.valid_moves(i, j, board):
                    moves.append(((i, j), move))
    return moves

def minimax(board_obj, depth, alpha, beta, maximizing):
    board = board_obj.grid
    color = 'black' if maximizing else 'white'
    if depth == 0:
        return evaluate_board(board), None

    best_move = None
    if maximizing:
        max_eval = float('-inf')
        for move in get_all_moves(board, color):
            new_board_obj = copy.deepcopy(board_obj)
            new_board_obj.move_piece(*move)
            eval, _ = minimax(new_board_obj, depth - 1, alpha, beta, False)
            if eval > max_eval:
                max_eval = eval
                best_move = move
            alpha = max(alpha, eval)
            if beta <= alpha:
                break
        return max_eval, best_move
    else:
        min_eval = float('inf')
        for move in get_all_moves(board, color):
            new_board_obj = copy.deepcopy(board_obj)
            new_board_obj.move_piece(*move)
            eval, _ = minimax(new_board_obj, depth - 1, alpha, beta, True)
            if eval < min_eval:
                min_eval = eval
                best_move = move
            beta = min(beta, eval)
            if beta <= alpha:
                break
        return min_eval, best_move
