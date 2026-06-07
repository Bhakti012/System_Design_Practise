class Board:
    def __init__(self):
        self.grid =  [[' ' for _ in range(3)] for _ in range(3)]

    def display(self): 
        for row in self.grid:
            print("|".join(row))        
            print("-" * 9)              
    
    def is_valid_move(self, row: int, column: int): 
        return 0<= row < 3 and 0 <= column < 3 and self.grid[row][column] == ' '

    def place_move(self, row, col, symbol):
        if not self.is_valid_move(row, col): 
            return False
        
        self.grid[row][col] = symbol
        return True
        
    
    def is_draw(self):
        for row in self.grid:
            if ' ' in row:
                return False
        return True 

    def check_winner(self):
        for row in self.grid:
            if row[0] == row[1] == row[2] != ' ':
                return True
        
        for col in range(3):
            if self.grid[0][col] == self.grid[1][col] == self.grid[2][col] != ' ':
                return True
            
        if self.grid[0][0] == self.grid[1][1] == self.grid[2][2] != ' ':
            return True

        if self.grid[2][0] == self.grid[1][1] == self.grid[0][2] != ' ':
            return True

        return False 

class Player:
    def __init__(self, name, symbol):
        self.Name = name
        self.Symbol = symbol

class TicTacToe:
    def __init__(self):
        self.board = Board()
        self.players = [Player("player1", "X"), Player("player2", "O")]
        self.current_player_index = 0
        
    def switch_turn(self):
        self.current_player_index = 1 - self.current_player_index   

    def play(self):
        while True:
            current_player = self.players[self.current_player_index]

            self.board.display()
            
            print(f"{current_player.Name}'s turn, ({current_player.Symbol})")

            try:
                row = int(input("Enter row (0 to 2): "))
                col = int(input("Enter column (0 to 2): "))
            except ValueError:
                print("Please enter valid numbers.\n") 
                continue

            if not self.board.place_move(row, col, current_player.Symbol):
                print("Invalid move. Try again.\n") 
                continue

            if self.board.check_winner():
                self.board.display()
                print("Hurray! The Winner is: ", current_player.Name)
                break
                
            if self.board.is_draw():
                self.board.display()
                print("Game Over: Draw")
                break
            
            self.switch_turn()

                
game = TicTacToe()
game.play()
                
            




   




