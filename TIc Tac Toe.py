
chosen = False
def X_or_O():
    global chosen
    while not chosen:

        

        invalidInput = True

        while invalidInput:
            result = str(input("Player one, do you want X or O?   "))

            if result == "x".lower().strip():
                  playerOneMove ="X"
                  playerTwoMove = "O"
                  chosen = True
                  return playerOneMove, playerTwoMove
            elif result == "o".lower().strip():
                playerOneMove ="O"
                playerTwoMove = "X"
                chosen = True
                return playerOneMove, playerTwoMove
            else:
                print("Not an X or O")
                


def display_board():

    print("-------------")
    print("|   |   |   | ")
    print("| 1 | 2 | 3 | ")
    print("|   |   |   | ")
    print("-------------")
    print("|   |   |   | ")
    print("| 4 | 5 | 6 | ")
    print("|   |   |   | ")
    print("-------------")
    print("|   |   |   | ")
    print("| 7 | 8 | 9 | ")
    print("|   |   |   | ")
    print("-------------")

def start_display_board():
    global gameHasEnded  

    while not gameHasEnded:
        board = make_a_move()

        print("-------------")
        print("|   |   |   | ")
        print(f"| {board[0]} | {board[1]} | {board[2]} | ")
        print("|   |   |   | ")
        print("-------------")
        print("|   |   |   | ")
        print(f"| {board[3]} | {board[4]} | {board[5]} | ")
        print("|   |   |   | ")
        print("-------------")
        print("|   |   |   | ")
        print(f"| {board[6]} | {board[7]} | {board[8]} | ")
        print("|   |   |   | ")
        print("-------------")


def game_on():
    invalidInput = True

    while invalidInput:
        keepPlaying = input("Do you want to keep playing? Yes or No: \n   ")
        
        if keepPlaying == "yes".lower():
            invalidInput = False
            display_board()
            start_display_board()
        elif keepPlaying == "no".lower():
            invalidInput = False
            print("Thanks for playing!")
            
        else:
            invalidInput = True
            print("Sorry, that was not yes or no")

gameHasEnded = False
def game_over():

    global gameHasEnded

    
    

    winning_combinations = [
    [0, 1, 2],  # Top row
    [3, 4, 5],  # Middle row
    [6, 7, 8],  # Bottom row
    [0, 3, 6],  # Left column
    [1, 4, 7],  # Middle column
    [2, 5, 8],  # Right column
    [0, 4, 8],  # Diagonal top-left to bottom-right
    [2, 4, 6]   # Diagonal top-right to bottom-left
                            ]   

    board = availableNumbers
    
    

    for combo in winning_combinations:
        Xcount = 0  # reset count for each combination
        Ocount = 0

        for index in combo:
            almostValue = board[index]
            value = str(almostValue).lower()
            if value == 'x':
                Xcount += 1
            elif value == 'o':
                Ocount += 1

           

        if Xcount == 3:
            print("Player X wins!")
            
            gameHasEnded = True
            return gameHasEnded
        if Ocount == 3:
            print("Player O wins!")
            
            gameHasEnded = True
            return gameHasEnded
        
        draw = True
        for pos in board:
             if type(pos) == int:
                draw = False
                break

        if draw:
            print("Game Draw!")
            gameHasEnded = True
            return gameHasEnded

   
   

    

# Global variables
has_run = False
playerTwoGo = False
playerOneXOrO = ""
playerTwoXOrO = ""
availableNumbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
def make_a_move():
    global has_run
    global playerOneXOrO
    global playerTwoXOrO
    global playerTwoGo
    global availableNumbers
    global gameHasEnded

    if gameHasEnded:
        exit()
    
  

    if not has_run :
        playerOneXOrO, playerTwoXOrO =  X_or_O()
        has_run = True

    
    

    while not playerTwoGo:
        

        playerOneMove = input("Player One please enter a position: ")
        if not playerOneMove.isdigit():
            print("Invalid move, please try again.")
            continue
        elif not int(playerOneMove) in range(1, 10):
            print("Invalid move, please try again.")
            continue
            
            
            
            

        else:
            playerOneMove = int(playerOneMove)

            if availableNumbers[playerOneMove - 1] in ['X', 'O']:
                 print("Position already taken, please try again.")
                 continue  # keep asking Player One for a valid move


            playerTwoGo = True
            for num in availableNumbers:
                
                if num == playerOneMove:
                    availableNumbers[num-1] = playerOneXOrO
                    game_over()
                    return availableNumbers
                
    while playerTwoGo:
        

        playerTwoMove = input("Player Two please enter a position: ")
        if not playerTwoMove.isdigit():
            print("Invalid move, please try again.")
            continue
        elif not int(playerTwoMove) in range(1, 10):
            print("Invalid move, please try again.")
            continue
        else:
            playerTwoMove = int(playerTwoMove)  
            if availableNumbers[playerTwoMove - 1] in ['X', 'O']:
                print("Position already taken, please try again.")
                continue  # keep asking Player One for a valid move

            playerTwoGo = False
            for num in availableNumbers:
                
                if num == playerTwoMove:
                    availableNumbers[num-1] = playerTwoXOrO
                    game_over()
                    return availableNumbers
                    
                    
                    
            
            
            
        



game_on()


