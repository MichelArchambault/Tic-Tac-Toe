board = [
      ['_','_','_'],
      ['_','_','_'],
      ['_','_','_']
    ]

def print_board():
  # 1. Print the board
  for row in range(3):
    for col in range(3):
      print(board[row][col], end = ' ')
    print()
  print()




def main():
  print("TIC-TAC-TOE!")
  print_board()
  mark = "X"
  while True: 
    print("input next move in col, row (Ex: 1,0)")
    # 2. get input from the users, and store it in row, col
    print("type in your input!")
    player_input = input()
    row, col = player_input.split(",")
    row = int(row)
    col = int(col)
    print(f"row: {row}, col: {col}")

    # 3. set the value of the board at the row & col, to mark
    board[row][col] = mark
    # 4. print the board out
    print_board()
    # 5. switch the mark for the next player
    if mark == "X":
      mark = "O"
    else:
      mark = "x"
# Run the game. . . 
main()
