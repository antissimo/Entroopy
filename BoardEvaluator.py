import chess
from Config import PIECE_VALUES, PIECE_SQUARE_TABLES,PIECE_SQUARE_TABLES_MULTIPLIER,MOBILITY_BONUS_MULTIPLIER,EVALUATE_MATERIAL,EVALUATE_MOBILITY,EVALUATE_PST,EVALUATE_KING_SAFETY,KING_SAFETY_PENALTY

class BoardEvaluator():
	def __init__(self, board):
		self.board = board

	def evaluate(self,board = None,print_debug = False):

		if (board):
			self.board = board
		if self.board.is_checkmate():
			if self.board.turn == chess.WHITE:
				return -float('inf')
			else:
				return float('inf')
		score = 0

		material = self.evaluate_material()
		pst = self.evaluate_pst()
		mobility = self.evaluate_mobility()
		king_safety = self.evaluate_king_safety()

		score += material
		score += pst
		score += mobility
		score += king_safety

		if (print_debug):
			print(f"Ukupna evaluacija: {score} Materijal: {material} Pst: {pst} Mobilnost: {mobility} Sigurnost kralja: {king_safety}")		
		
		return score

	def evaluate_material(self):
		if (not EVALUATE_MATERIAL):
			return 0
		score = 0
		for square in chess.SQUARES:
				piece = self.board.piece_at(square)
				if piece is None:
					continue

				base_value = PIECE_VALUES[piece.piece_type]

				if piece.color == chess.WHITE:
					score += base_value 
				else:
					score -= base_value 
		return score
	

	
	def evaluate_pst(self):
		if (not EVALUATE_PST):
			return 0
		score = 0
		for square in chess.SQUARES:
				piece = self.board.piece_at(square)
				if piece is None:
					continue
				pst_value = PIECE_SQUARE_TABLES[piece.piece_type][
							square if piece.color == chess.WHITE else chess.square_mirror(square)
						] 
				if piece.color == chess.WHITE:
					score += pst_value 
				else:
					score -= pst_value 
		return score * PIECE_SQUARE_TABLES_MULTIPLIER
	

	def evaluate_mobility(self):
		if (not EVALUATE_MOBILITY):
			return 0
		
		original_turn = self.board.turn
		
		self.board.turn = chess.WHITE
		white_mobility = self.board.legal_moves.count()
		
		self.board.turn = chess.BLACK
		black_mobility = self.board.legal_moves.count()
		
		self.board.turn = original_turn
		
		return (white_mobility - black_mobility) * MOBILITY_BONUS_MULTIPLIER
	
	def evaluate_king_safety(self):
		if (not EVALUATE_KING_SAFETY):
			return 0
		
		white_king_penalty = len(list(self.board.attackers(chess.BLACK, self.board.king(chess.WHITE)))) 
		black_king_penalty = len(list(self.board.attackers(chess.WHITE, self.board.king(chess.BLACK))))

		return (black_king_penalty - white_king_penalty) * KING_SAFETY_PENALTY
