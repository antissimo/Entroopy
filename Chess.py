# main.py
import chess
import time
from HumanPlayer import HumanPlayer
from BotPlayer import BotPlayer
from GUI import ChessGUI
from BoardEvaluator import BoardEvaluator
from BoardSerializer import BoardSerializer

def main():
    
    human = HumanPlayer(chess.WHITE)
    bot = BotPlayer(chess.BLACK)

    board = chess.Board()
    
    gui = ChessGUI(board)
    
    bot.board = board
    
    print("\nGame started! Click on pieces to select and move.")
    print("ESC to exit.\n")
    
    while gui.is_running() and not board.is_game_over():
        gui.draw()
        
        current_player_is_human = (
            (board.turn == chess.WHITE) 
        )

        
        
        if current_player_is_human:
            move_made = gui.handle_events(human)
            if move_made is not None:
                if move_made in board.legal_moves:

                    board.push(move_made)
                    bot.board = board  
                    gui.update(board, move_made)
                    print(f"Your move: {move_made.uci()}")
                    if board.is_game_over():
                        break
        

        else:
            gui.draw()
            
            start_time = time.time()
            
            bot_move = bot.get_move()
            
            thinking_time = time.time() - start_time
            print(f"Bot thought for {thinking_time:.1f} seconds")
            BoardEvaluator().evaluate(board= board,print_debug=True)
            print(move_made)

            if bot_move and bot_move in board.legal_moves:
                board.push(bot_move)
                gui.update(board, bot_move)
                if board.is_game_over():
                    break
            else:
                print("Error: Bot generated illegal move!")
                break
    
    gui.draw()
    
    result = ""
    if board.is_checkmate():
        winner = "White" if board.turn == chess.BLACK else "Black"
        result = f"Checkmate! {winner} wins!"
    elif board.is_stalemate():
        result = "Stalemate! Game drawn."
    elif board.is_insufficient_material():
        result = "Draw by insufficient material."
    elif board.is_seventyfive_moves():
        result = "Draw by 75-move rule."
    elif board.is_fivefold_repetition():
        result = "Draw by fivefold repetition."
    else:
        result = "Game ended."

    waiting = True
    while waiting and gui.is_running():
        gui.draw()
        for event in pygame.event.get():
            if event.type == pygame.QUIT or event.type == pygame.KEYDOWN:
                waiting = False
    
    gui.quit()


def serializor():
    human = HumanPlayer(chess.WHITE)
    bot = BotPlayer(chess.BLACK)

    board = chess.Board()

    print (BoardSerializer().serialize(board))


if __name__ == "__main__":
    import pygame 
    serializor()