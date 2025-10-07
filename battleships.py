import random

gridSize = 5 # Default size.
showShips = 'n'
shotsRemaining = 20
msg = ""

while True:
    try:
        gridSize = int(input("Enter grid size (min 5, max 10): "))
        if gridSize >= 5 & gridSize <= 10:
            break
        else:
            print("Please enter a number between 5 and 10.")
    except ValueError:
        print("That wasn't a number!")
        
while True:
    showShips = str(input("Display ships? (y/n): ").lower())
    if showShips == 'y' or showShips == 'n':
        break
    else:
        print("Please enter yes (y), or no (n).")

shipBoard = [["~"] * gridSize for _ in range(gridSize)]
displayBoard = [["~"] * gridSize for _ in range(gridSize)]

def PrintBoard():
    if showShips == 'y':
        board = shipBoard
    else:
        board = displayBoard
    print("  " + " ".join(str(i+1) for i in range (len(board))))
    for rowIndex, row in enumerate(board):
        rowLabel = chr(65 + rowIndex)
        print(rowLabel + " " + " ".join(row))
    
def PlaceShip(board, length):
    gridSize = len(board)
    while True:
        direction = random.choice(["horizontal", "vertical"])
        row = random.randint(0, gridSize -1)
        col = random.randint(0, gridSize -1)
        
        if direction == "horizontal":
            if col + length > gridSize:
                continue
        else:
            if row + length > gridSize:
                continue
            
        clear = True        
        for i in range(length):
            r = row + (i if direction == "vertical" else 0)
            c = col + (i if direction == "horizontal" else 0)
            if board[r][c] == 'S':
                clear = False
                break
        if not clear:
            continue
        
        for i in range(length):
            r = row + (i if direction == "vertical" else 0)
            c = col + (i if direction == "horizontal" else 0)
            board[r][c] = 'S'
            print(r, c)
        break
    
PlaceShip(shipBoard, 4)
PlaceShip(shipBoard, 3)
PlaceShip(shipBoard, 3)
PlaceShip(shipBoard, 2)

def TakeShot(shipBoard, displayBoard):
    global msg
    while True:        
        print("\n")
        PrintBoard()
        print("\n")
        if msg != "":
            print (msg)
            msg = ""
        print("Shots remaining: " + str(shotsRemaining))        
        coordinates = input("Enter target coordinates: ").upper().strip()
        if len(coordinates) < 2:
            msg = ("Invalid input. Try again (e.g. A5).")
            continue
        
        targetRow = coordinates[0]
        targetCol = coordinates[1:]
        
        if not targetRow.isalpha():
            msg = ("Invalid input. Try again (e.g. A5).")
            continue
        if not targetCol.isdigit():
            msg = ("Invalid input. Try again (e.g. A5).")
            continue
        
        row = ord(targetRow) - ord('A')
        col = int(targetCol) - 1
        
        if row < 0 or row >= len(shipBoard) or col < 0 or col >= len(shipBoard[0]):
            msg = ("That shot is out of bounds! Try again.")
            continue
        
        if displayBoard[row][col] != "~":
            msg = ("You've already shot there! Try again.")
            continue
        
        if shipBoard[row][col] == "S":
            msg = ("Hit!")
            displayBoard[row][col] = "X"
            shipBoard[row][col] = "H"
        else:
            msg = ("Miss!")
            displayBoard[row][col] = "O"
        break

while shotsRemaining > 0:
    TakeShot(shipBoard, displayBoard)
    shotsRemaining -= 1
    
    
# to do
# add game over (display both boards side by side to reveal where ships were)
# add victory (when no S's are in the shipboard, player wins)
# configure how many ships are in the game
# configure how many shots the player has