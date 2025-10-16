from game import TicTacToeGame
from player import Player , AIRandomPlayer, PeekAheadAIPlayer

def main():
  game = TicTacToeGame()
  players = [
    AIRandomPlayer("X"),
    PeekAheadAIPlayer("O")
  ]

  print(game.welcome)
  game.reset_board()
  game.print_board()
  x = 0
  tie = 0
  Xwins = 0
  Owins = 0
  while x<1000:
    for player in players:
        
        row, col = player.get_move(game)
        game.mark_board(player.mark, row, col)
        game.print_board()

        if game.check_win(player.mark):
            
            if player.mark == "X":
              Xwins += 1
            else:
               Owins += 1
            
            game.reset_board()
            break
        if game.check_tie():
            tie += 1
            print("Cats Game! You both lost.")
            print("Lets Play Again!")
            game.reset_board()
            print(f'O:{Owins} X{Xwins}, tie: {tie}')
            break
        x += 1
            

main()
