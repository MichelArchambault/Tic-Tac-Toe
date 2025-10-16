from game import TicTacToeGame
import random
from copy import deepcopy 
class Player:
    def __init__(self, mark ):
        self.mark = mark


    def get_move(self, game):
        while True:
            try:
                print("input next move in col, row")
                row, col = input().split(',')
                row = int(row)
                col = int(col)
                if game.position_is_valid(row, col):
                    return (row,col)
                print("You can't go there, try again!")
            except :
                print("Invalid input, Try again")

class AIRandomPlayer:
    def __init__(self, mark ):
        self.mark = mark

    def get_move(self, game):
        # gather available spaces
        # randomily choose one
        #retrun row and col
        available_spaces = game.get_available_spaces()

        row, col = random.choice(available_spaces)

        return (row,col)

class PeekAheadAIPlayer(Player):
    def __init__(self, mark):
        super().__init__(mark)

    def get_move(self, game):
        available_spaces = game.get_available_spaces()
        for row, col in available_spaces:
            
            future_game = TicTacToeGame()
            future_game.board = deepcopy(game.board)

            future_game.board[row][col] = self.mark
            if future_game.check_win(self.mark):
                return row, col
            
        opposite_mark = 'X' if self.mark == 'O' else 'O'
        
        for row, col in available_spaces:
            future_game = TicTacToeGame()
            future_game.board = deepcopy(game.board)
            future_game.board[row][col] = opposite_mark
            if future_game.check_win(opposite_mark):
                return (row, col)

        # corners = [(0,0), (2,0), (2,2), (0,2)]

        # for corner in corners:
        #     if game.board[corner[0]][corner[1]] == opposite_mark and (1,1) in available_spaces:
        #         return (1,1)

        row, col = random.choice(available_spaces)
        return (row, col)
            
        # copy game board
        # each available spot: put mark on board, test if it wins, retrun spot we should go
        #if none do pick random spot

    