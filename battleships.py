import random
import sys

gridSize = 5 # Default size.
shotsRemaining = 20 # Default shots.
shipChar = 65
totalShips = 0
msg = ""
showShips = 'n'
difficulty = "normal"

shipBoard = []
displayBoard = []

totalGrid = 25
shipRatio = 0.20
shotRatio = 0.75

difficulties = {
    "easy" : {"shipRatio": 0.25, "shotRatio": 0.80},
    "normal" : {"shipRatio": 0.20, "shotRatio": 0.75},
    "hard" : {"shipRatio": 0.15, "shotRatio": 0.70}
}
inputMap = {
    "e" : "easy",
    "n" : "normal",
    "h" : "hard"
}        
        
def SetupGame():
    global shipRatio, shotRatio, shotsRemaining, totalGrid, shipBoard, displayBoard, showShips
    print("Welcome to Battleships!")
    # Set difficulty.
    while True:        
        try:
            userInput = input("Please select a difficulty (easy, normal, hard): ").lower().strip()
            if userInput in inputMap:
                difficultyKey = inputMap[userInput]
            else:
                difficultyKey = userInput
            shipRatio = difficulties[difficultyKey]["shipRatio"]
            shotRatio = difficulties[difficultyKey]["shotRatio"]
            break
        except KeyError:
            print("Invalid difficulty.")        
    # Set gridsize and shots.    
    while True:
        try:
            gridSize = int(input("Please enter grid size (min 5, max 10): "))
            if 5 <= gridSize <= 10:
                totalGrid = gridSize * gridSize
                shotsRemaining = round(totalGrid * shotRatio)
                shipBoard = [["~"] * gridSize for _ in range(gridSize)]
                displayBoard = [["~"] * gridSize for _ in range(gridSize)]
                break
            else:
                print("Please enter a number between 5 and 10.")
        except ValueError:
            print("That wasn't a number!")
    # Set ship visibility (for debugging or fun)
    while True:
        showShips = str(input("Display ships? (y/n): ").lower())
        if showShips == 'y' or showShips == 'n':
            break
        else:
            print("Please enter yes (y), or no (n).")

def PrintBoard(sBoard, dBoard):
    if showShips == 'y':
        board = sBoard
    else:
        board = dBoard
    print("  " + " ".join(str(i+1) for i in range (len(board))))
    for rowIndex, row in enumerate(board):
        rowLabel = chr(65 + rowIndex)
        print(rowLabel + " " + " ".join(row))
        
def GameOver(board):
    print("\n")
    print("  " + " ".join(str(i+1) for i in range (len(board))))
    for rowIndex, row in enumerate(board):
        rowLabel = chr(65 + rowIndex)
        print(rowLabel + " " + " ".join(row))
    print ("\n\nGame over!")
    print("Ships remaining: " + str(totalShips))
    print("Shots remaining: " + str(shotsRemaining) + "\n")
    
def Victory(board):
    print("\n")
    print("  " + " ".join(str(i+1) for i in range (len(board))))
    for rowIndex, row in enumerate(board):
        rowLabel = chr(65 + rowIndex)
        print(rowLabel + " " + " ".join(row))    
    print ("\n\nWell done! You sank all the ships!")
    print("Ships remaining: " + str(totalShips))
    print("Shots remaining: " + str(shotsRemaining) + "\n")  
    sys.exit(0)
    
def SetShips():
    global shipBoard, totalGrid, totalShips, shipRatio
    shipTiles = round(totalGrid * shipRatio)
    availableSizes = [4, 3, 3, 2]
    PlaceShip(shipBoard, 4) # Always place a size 4 ship.
    totalShips += 1
    attempts = 0
    while shipTiles >= 2 and attempts < 100:
        if shipTiles == 2:
            PlaceShip(shipBoard, 2)
            totalShips += 1
            shipTiles -= 2
            break
        selectedShip = random.choice(availableSizes)
        if selectedShip <= shipTiles:
            PlaceShip(shipBoard, selectedShip)
            totalShips += 1
            shipTiles -= selectedShip
        attempts += 1    

def PlaceShip(board, length):
    global shipChar
    shipSymbol = chr(shipChar)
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
            if board[r][c] != '~':
                clear = False
                break
        if not clear:
            continue
        
        for i in range(length):
            r = row + (i if direction == "vertical" else 0)
            c = col + (i if direction == "horizontal" else 0)
            board[r][c] = shipSymbol
        shipChar += 1
        break
    
def TakeShot(shipBoard, displayBoard):
    global msg, totalShips
    while True:        
        print("\n")
        PrintBoard(shipBoard, displayBoard)
        print("\n")
        if msg != "":
            print (msg)
            msg = ""
        print("Ships remaining: " + str(totalShips))      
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
        
        if shipBoard[row][col] not in ["~", "!", "."]:            
            hitShip = shipBoard[row][col]
            displayBoard[row][col] = "!"
            shipBoard[row][col] = "!"
            if any(hitShip in row for row in shipBoard):
                msg = ("Hit!")
            else:
                msg = (f"You sunk ship {hitShip}!")
                totalShips -= 1
                if totalShips == 0:
                    Victory(shipBoard)
        else:
            msg = ("Miss!")
            displayBoard[row][col] = "."
            shipBoard[row][col] = "."
        break

SetupGame()
SetShips()

while shotsRemaining > 0:
    TakeShot(shipBoard, displayBoard)
    shotsRemaining -= 1

GameOver(shipBoard)