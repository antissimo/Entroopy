from BoardEvaluator import BoardEvaluator
from Config import MOVE_CALCULATE_DEPTH
import chess

class BotPlayer():
    def __init__(self, color):
        self.board = None
        self.color = color
        self.multiplier = 1 if color == chess.WHITE else -1

    def search(self, depth):
        if depth == 0 or self.board.is_game_over():
            return BoardEvaluator(self.board).evaluate() * (1 if self.board.turn == chess.WHITE else -1)

        best_score = -float("inf")

        for move in self.board.legal_moves:
            self.board.push(move)
            score = -self.search(depth - 1) 
            self.board.pop()

            if score > best_score:
                best_score = score

        return best_score
    def negamax(self, depth, alpha=-float('inf'), beta=float('inf')):


        # Leaf node: evaluate
        if depth == 0 or self.board.is_game_over():
            return BoardEvaluator(self.board).evaluate() * (1 if self.board.turn == chess.WHITE else -1)

        max_eval = -float('inf')

        for move in self.board.legal_moves:
            self.board.push(move)
            score = -self.negamax(depth - 1, -beta, -alpha)  # Negate for opponent
            self.board.pop()

            if score > max_eval:
                max_eval = score

            alpha = max(alpha, score)  # Update alpha
            if alpha >= beta:
                break  # Beta cutoff (prune branch)

        return max_eval
    def find_best_move(self, depth):
        best_move = None
        best_score = -float("inf")

        for move in self.board.legal_moves:
            self.board.push(move)
            score = -self.negamax(depth - 1, -float('inf'), float('inf'))
            self.board.pop()

            if score > best_score:
                best_score = score
                best_move = move

        return best_move




    def get_move(self):
        self.moves = self.board.legal_moves
        
        total_pieces = self.board.piece_map() 
        piece_count = len(self.board.piece_map())

        depth = MOVE_CALCULATE_DEPTH
        if (piece_count < 10):
            depth += 1

        if (piece_count < 5):
            depth += 1
        
        move = self.find_best_move(depth)

        print (move)
        return move
