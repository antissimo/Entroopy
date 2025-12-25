# ChessGUI.py
import pygame
import chess

# Constants
WIDTH, HEIGHT = 600, 600
TILE_SIZE = WIDTH // 8
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
LIGHT_BROWN = (240, 217, 181)
DARK_BROWN = (181, 136, 99)
HIGHLIGHT_COLOR = (186, 202, 68, 180)  # Semi-transparent green
SELECT_COLOR = (105, 157, 76, 180)     # Semi-transparent darker green
LAST_MOVE_COLOR = (205, 210, 106, 150) # Semi-transparent yellow for last move
CHECK_COLOR = (255, 0, 0, 150)         # Semi-transparent red for check

# Unicode pieces mapping
UNICODE_PIECES = {
    "r": "♜", "n": "♞", "b": "♝", "q": "♛", "k": "♚", "p": "♟",
    "R": "♖", "N": "♘", "B": "♗", "Q": "♕", "K": "♔", "P": "♙",
}

class ChessGUI:
    def __init__(self, board, player_is_white=True):
        self.board = board
        self.player_is_white = player_is_white
        
        # Initialize pygame
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Chess - PyGame")
        
        # Load font for pieces
        self.font = pygame.font.SysFont('segoeuisymbol', TILE_SIZE // 2)
        
        # Game state
        self.selected_square = None
        self.valid_moves = []
        self.game_over = False
        self.message = ""
        self.last_move = None
        self.running = True
        
    def draw_board(self):
        """Draw the chess board with highlights"""
        for row in range(8):
            for col in range(8):
                # Determine square color
                if (row + col) % 2 == 0:
                    color = LIGHT_BROWN
                else:
                    color = DARK_BROWN
                
                # Draw square
                pygame.draw.rect(self.screen, color, 
                               (col * TILE_SIZE, row * TILE_SIZE, 
                                TILE_SIZE, TILE_SIZE))
        
        # Highlight last move
        if self.last_move:
            self.highlight_square(self.last_move.from_square, LAST_MOVE_COLOR)
            self.highlight_square(self.last_move.to_square, LAST_MOVE_COLOR)
        
        # Highlight valid moves for selected piece
        for move in self.valid_moves:
            self.highlight_square(move.to_square, HIGHLIGHT_COLOR)
        
        # Highlight selected square
        if self.selected_square is not None:
            self.highlight_square(self.selected_square, SELECT_COLOR)
        
        # Highlight king if in check
        if self.board.is_check():
            king_square = self.board.king(self.board.turn)
            self.highlight_square(king_square, CHECK_COLOR)
        
        # Draw coordinates
        self.draw_coordinates()
    
    def highlight_square(self, square, color):
        """Highlight a square with a semi-transparent color"""
        # Convert chess square to pygame coordinates
        file = chess.square_file(square)
        rank = chess.square_rank(square)
        
        # Flip for white perspective (human always sees from their perspective)
        if self.player_is_white:
            row = 7 - rank
        else:
            row = rank
        
        col = file if self.player_is_white else 7 - file
        
        # Create a surface for the highlight
        highlight = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
        highlight.fill(color)
        self.screen.blit(highlight, (col * TILE_SIZE, row * TILE_SIZE))
    
    def draw_coordinates(self):
        """Draw file and rank coordinates"""
        font_small = pygame.font.SysFont('Arial', 14)
        files = "abcdefgh"
        ranks = "12345678"
        
        for i in range(8):
            # Files at bottom
            file_text = files[i] if self.player_is_white else files[7-i]
            text = font_small.render(file_text, True, BLACK)
            self.screen.blit(text, (i * TILE_SIZE + 5, HEIGHT - 20))
            
            # Ranks on left
            rank_text = ranks[7-i] if self.player_is_white else ranks[i]
            text = font_small.render(rank_text, True, BLACK)
            self.screen.blit(text, (5, i * TILE_SIZE + 5))
    
    def draw_pieces(self):
        """Draw all pieces on the board"""
        for square in chess.SQUARES:
            piece = self.board.piece_at(square)
            if piece:
                symbol = UNICODE_PIECES[piece.symbol()]
                
                # Get piece position
                file = chess.square_file(square)
                rank = chess.square_rank(square)
                
                # Convert to pygame coordinates (based on perspective)
                if self.player_is_white:
                    col = file
                    row = 7 - rank
                else:
                    col = 7 - file
                    row = rank
                
                # Draw piece
                piece_color = WHITE if piece.color == chess.WHITE else BLACK
                text = self.font.render(symbol, True, piece_color)
                
                # Center the piece in the square
                text_rect = text.get_rect(center=(
                    col * TILE_SIZE + TILE_SIZE // 2,
                    row * TILE_SIZE + TILE_SIZE // 2
                ))
                self.screen.blit(text, text_rect)
    
    def draw_status(self):
        """Draw game status message"""
        if self.message:
            font = pygame.font.SysFont('Arial', 24)
            text = font.render(self.message, True, BLACK)
            text_rect = text.get_rect(center=(WIDTH // 2, HEIGHT - 30))
            self.screen.blit(text, text_rect)
    
    def get_square_from_pos(self, pos):
        """Convert mouse position to chess square"""
        x, y = pos
        
        # Determine row and column
        col = x // TILE_SIZE
        row = y // TILE_SIZE
        
        # Convert to chess coordinates based on perspective
        if self.player_is_white:
            file = col
            rank = 7 - row
        else:
            file = 7 - col
            rank = row
        
        # Check if valid square
        if 0 <= file <= 7 and 0 <= rank <= 7:
            return chess.square(file, rank)
        return None
    
    def handle_click(self, pos, human_player):
        """Handle mouse click on the board"""
        if self.game_over:
            return None
        
        square = self.get_square_from_pos(pos)
        if square is None:
            return None
        
        # If it's not human's turn, ignore clicks
        current_player_is_human = (
            (self.board.turn == chess.WHITE and self.player_is_white) or
            (self.board.turn == chess.BLACK and not self.player_is_white)
        )
        
        if not current_player_is_human:
            return None
        
        piece = self.board.piece_at(square)
        move_made = None
        
        # If a square is already selected
        if self.selected_square is not None:
            # Check if clicking on the same square (deselect)
            if square == self.selected_square:
                self.selected_square = None
                self.valid_moves = []
            else:
                # Try to make a move
                move = None
                for valid_move in self.valid_moves:
                    if (valid_move.from_square == self.selected_square and 
                        valid_move.to_square == square):
                        move = valid_move
                        break
                
                if move:
                    # Check for pawn promotion
                    piece = self.board.piece_at(self.selected_square)
                    if (piece and piece.piece_type == chess.PAWN and
                        ((chess.square_rank(square) == 7 and piece.color == chess.WHITE) or
                         (chess.square_rank(square) == 0 and piece.color == chess.BLACK))):
                        
                        # Handle pawn promotion
                        move = self.handle_promotion(move)
                        if not move:
                            return None  # User cancelled promotion
                    
                    # Make the move through human player
                    human_player.make_move(move)
                    self.last_move = move
                    self.selected_square = None
                    self.valid_moves = []
                    move_made = move
                    
                    # Check for game over
                    self.check_game_over()
        
        # Select a new square
        elif piece and piece.color == self.board.turn:
            self.selected_square = square
            self.valid_moves = [
                move for move in self.board.legal_moves
                if move.from_square == square
            ]
        
        return move_made
    
    def handle_promotion(self, move):
        """Handle pawn promotion by asking user for piece choice"""
        # For simplicity, we'll always promote to queen
        # You can enhance this with a proper UI for piece selection
        return chess.Move(move.from_square, move.to_square, promotion=chess.QUEEN)
    
    def check_game_over(self):
        """Check if the game is over and set appropriate message"""
        if self.board.is_checkmate():
            winner = "Black" if self.board.turn == chess.WHITE else "White"
            self.message = f"Checkmate! {winner} wins!"
            self.game_over = True
        elif self.board.is_stalemate():
            self.message = "Stalemate! Game drawn."
            self.game_over = True
        elif self.board.is_insufficient_material():
            self.message = "Draw by insufficient material."
            self.game_over = True
        elif self.board.is_seventyfive_moves():
            self.message = "Draw by 75-move rule."
            self.game_over = True
        elif self.board.is_fivefold_repetition():
            self.message = "Draw by fivefold repetition."
            self.game_over = True
        elif self.board.is_check():
            self.message = "Check!"
        else:
            self.message = ""
    
    def update(self, board, last_move=None):
        """Update the GUI with new board state"""
        self.board = board
        if last_move:
            self.last_move = last_move
        self.check_game_over()
    
    def draw(self):
        """Draw everything on the screen"""
        self.screen.fill(WHITE)
        self.draw_board()
        self.draw_pieces()
        self.draw_status()
        pygame.display.flip()
    
    def handle_events(self, human_player):
        """Handle pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
                return None
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left click
                    return self.handle_click(event.pos, human_player)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                    return None
        return None
    
    def is_running(self):
        """Check if the GUI is still running"""
        return self.running
    
    def quit(self):
        """Clean up pygame"""
        pygame.quit()