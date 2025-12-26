import chess


## BLANK 0
## WHITE PAWN 1
## WHITE KNIGHT 2
## WHITE BISHOP 3
## WHITE ROOK 4
## WHITE ROOK (CAN CASTLE) 5
## WHITE QUEEN 6
## WHITE KING 7
## EN PASSANT 8
## BLACK PAWN 9
## BLACK KNIGHT 10
## BLACK BISHOP 11
## BLACK ROOK 12
## BLACK ROOK (CAN CASTLE) 13
## BLACK QUEEN 14
## BLACK KING 15



piece_serialization = {
	chess.PAWN: 1,
	chess.KNIGHT: 2,
	chess.BISHOP: 3,
	chess.ROOK: 4,
	chess.QUEEN: 5,
	chess.KING: 6
}

class BoardSerializer():
	def __init__(self):
		pass

	def serialize(self, board):
		self.board = board
		serialization = []
		
		for i in range(8):
			for j in range(8):
				serialization.extend(self.square_serialization(chess.square(i, j)))
				
		return ''.join(serialization)
	
	def square_serialization(self, square):
		piece = self.board.piece_at(square)
		if (not piece):
			if (self.board.ep_square == square):
				return "1000"
			else:
				return "0000"
		value = piece_serialization[piece.piece_type]

		if (piece.color == chess.BLACK):
			value += 8

		if (piece.piece_type == chess.ROOK and self.board.castling_rights & square):
			value +=1
		return get_binary(value)

def get_binary(value):
	return ''.join([
		str(int(bool(value & 8))),
		str(int(bool(value & 4))),
		str(int(bool(value & 2))),
		str(int(bool(value & 1)))
	])