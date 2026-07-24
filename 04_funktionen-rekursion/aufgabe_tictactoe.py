#   | 1 | 2 | 3 |
#   -------------
#   | 4 | 5 | 6 |
#   -------------
#   | 7 | 8 | 9 |

board = []
currentPlayer = ""
winner = ""
# leer
# Gewinnen : checkVerti() , checkDiag(), checkHori()
# unetschieden : checkTie()
def boardIntial():
    for i in range(10):
        board[i] = "-"

def printBoard():
    pass

def checkVerti():
    global winner
    if board[0] == board[1] == board[2] != "-":
        
        if board[0] == "X":
            winner = "X"
        else:
            winner = "O"
        return True 
    pass

def checkDiag():
    pass
def checkHori():
    pass

def changePlayer():
    pass

def checkWin():
    if checkVerti() or checkHori() or checkDiag():
        return True

def checkTie():
    pass


boardIntial()

while True:

   # unsere funktionen!