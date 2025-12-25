import chess
from Config import PIECE_VALUES, PIECE_SQUARE_TABLES,PIECE_SQUARE_TABLES_MULTIPLIER,MOBILITY_BONUS_MULTIPLIER,EVALUATE_MATERIAL,EVALUATE_MOBILITY,EVALUATE_PST,EVALUATE_KING_SAFETY,KING_SAFETY_PENALTY

class BoardEvaluator():
	def __init__(self, board):
		self.board = board

	def evaluate(self):

		if self.board.is_checkmate():
			if self.board.turn == chess.WHITE:
				return -float('inf')
			else:
				return float('inf')
		score = 0

		if (EVALUATE_MATERIAL):
			for square in chess.SQUARES:
				piece = self.board.piece_at(square)
				if piece is None:
					continue

				base_value = PIECE_VALUES[piece.piece_type]
				pst_value = PIECE_SQUARE_TABLES[piece.piece_type][
					square if piece.color == chess.WHITE else chess.square_mirror(square)
				] * PIECE_SQUARE_TABLES_MULTIPLIER if EVALUATE_PST else 0
				
				
				if piece.color == chess.WHITE:
					score += base_value + pst_value
				else:
					score -= base_value + pst_value

		if (EVALUATE_MOBILITY):
			original_turn = self.board.turn
			
			self.board.turn = chess.WHITE
			white_mobility = len(list(self.board.legal_moves))
			
			self.board.turn = chess.BLACK
			black_mobility = len(list(self.board.legal_moves))
			
			self.board.turn = original_turn
			
			score += (white_mobility - black_mobility) * MOBILITY_BONUS_MULTIPLIER

		if (EVALUATE_KING_SAFETY):
			white_king = self.board.king(chess.WHITE)
			black_king = self.board.king(chess.BLACK)

			white_king_penalty = 0
			black_king_penalty = 0
			
			if white_king:
				white_king_penalty = len(list(self.board.attackers(chess.BLACK, white_king))) * KING_SAFETY_PENALTY
			
			if black_king:
				black_king_penalty = len(list(self.board.attackers(chess.WHITE, black_king))) * KING_SAFETY_PENALTY

			score -= white_king_penalty  
			score += black_king_penalty  


		return score

