class Player:
    def __init__(self, color):
        self.color = color
        self.board = None 
    
    def make_move(self):
        raise NotImplementedError("Subclasses must implement make_move()")
    
    def is_bot(self):
        return False